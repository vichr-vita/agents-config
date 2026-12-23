#!/usr/bin/env bash
# Builds the Understand-Anything runtime that the `understand` skill uses.
#
#   scripts/setup.sh    # download, patch, build, and install; a no-op when current
#
# It downloads one pinned commit from GitHub and the packages in its lockfile from
# npm, and runs no package lifecycle scripts. It writes only the runtime directory
# and the pnpm store. To remove the runtime, delete the directory it prints.
set -euo pipefail

repository=https://github.com/KnowifyLab/Understand-Anything.git
commit=526d0b2a29bb4d63855e4f11e1bb2d9f6d219370 # v2.10.6

scripts="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
runtime="${XDG_DATA_HOME:-$HOME/.local/share}/understand-anything"
version="$commit $(cat "$scripts/setup.sh" "$scripts/runtime.patch" | sha256sum | cut -d' ' -f1)"

fail() {
  echo "Error: $*" >&2
  exit 1
}

if [[ -e "$runtime" && ! -f "$runtime/.version" ]]; then
  fail "$runtime exists, but this script did not create it"
fi
if [[ -f "$runtime/.version" && "$(<"$runtime/.version")" == "$version" ]]; then
  echo "The runtime is current: $runtime"
  exit 0
fi

for tool in git node pnpm python3; do
  command -v "$tool" >/dev/null || fail "$tool is not installed"
done
node -e 'process.exit(parseInt(process.versions.node) >= 22 ? 0 : 1)' || fail "Node.js 22 or newer is required, found $(node --version)"
pnpm_version="$(pnpm --version)"
((${pnpm_version%%.*} >= 10)) || fail "pnpm 10 or newer is required, found $pnpm_version"

mkdir -p "$(dirname "$runtime")"
build="$(mktemp -d "$runtime.build.XXXXXX")"
trap 'rm -rf "$build"' EXIT

git init -q --template= "$build/source"
cd "$build/source"
git fetch -q --depth 1 "$repository" "$commit"
git checkout -q --detach "$commit"
git apply --whitespace=nowarn "$scripts/runtime.patch"

plugin="$build/source/understand-anything-plugin"
stage="$build/stage"
mkdir -p "$stage"/{agents,packages,scripts,skills}
cp LICENSE "$stage/"
cp "$plugin"/{package.json,pnpm-lock.yaml,pnpm-workspace.yaml,vitest.shared.ts} "$stage/"
cp -r "$plugin/scripts/lib" "$stage/scripts/"
cp -r "$plugin/skills/understand" "$stage/skills/"
cp -r "$plugin"/packages/{core,dashboard,tree-sitter-dart-wasm,tree-sitter-swift-wasm,viewer} "$stage/packages/"
for agent in project-scanner file-analyzer assemble-reviewer architecture-analyzer \
  container-namer tour-builder code-lesson-writer graph-reviewer; do
  cp "$plugin/agents/$agent.md" "$stage/agents/"
done

cd "$stage"
export CI=true
pnpm install --frozen-lockfile --ignore-scripts
(cd packages/core && node_modules/.bin/tsc)
(cd packages/dashboard && node_modules/.bin/tsc -b && node_modules/.bin/vite build)
mkdir packages/viewer/bin/dist
cp packages/core/dist/staleness.js packages/viewer/bin/dist/
mv packages/dashboard/dist packages/viewer/dist

# The build tools are not needed at run time.
rm -rf node_modules packages/*/node_modules packages/dashboard
pnpm install --prod --frozen-lockfile --ignore-scripts --offline

node --input-type=module -e '
  const { TreeSitterPlugin } = await import(process.argv[1]);
  if (!TreeSitterPlugin) throw new Error("the core package has no parser");
' "$stage/packages/core/dist/index.js"

echo "$version" >"$stage/.version"
if [[ -e "$runtime" ]]; then
  mv "$runtime" "$build/previous"
fi
mv "$stage" "$runtime"
echo "Installed the runtime: $runtime"
