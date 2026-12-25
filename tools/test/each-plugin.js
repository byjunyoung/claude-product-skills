// The audit scripts live in more than one plugin while the old plugins and `product` sit side by
// side. A test file calls this once: it gets the scripts folder of the plugin under test (`fig`
// unless AUDIT_PLUGIN names another) and, on the first run, registers one test that runs the same
// file again for every other plugin carrying the script — so a copy is held to the tests of its
// original, and one that has gone missing fails.
//
//   const { PLUGIN, SCRIPTS } = require("./each-plugin")(__filename, "audit-struct.js");
const { test } = require("node:test");
const assert = require("node:assert");
const { existsSync } = require("node:fs");
const { join } = require("node:path");
const { spawnSync } = require("node:child_process");

const PLUGINS = ["fig", "product"];
const scriptsOf = (plugin) => join(__dirname, "..", "..", "plugins", plugin, "_common", "scripts");

module.exports = (file, script) => {
  const PLUGIN = process.env.AUDIT_PLUGIN || PLUGINS[0];
  if (!process.env.AUDIT_PLUGIN)
    for (const other of PLUGINS.slice(1)) {
      if (!existsSync(join(scriptsOf(other), script))) {
        test(`${other} has a copy of ${script}`, () => assert.fail(`${script} is not in ${scriptsOf(other)}`));
        continue;
      }
      test(`the same tests hold for ${other}'s copy of ${script}`, () => {
        const env = { ...process.env, AUDIT_PLUGIN: other };
        delete env.NODE_TEST_CONTEXT;                       // the child reports for itself, in plain text
        const r = spawnSync(process.execPath, [file], { env, encoding: "utf8" });
        assert.strictEqual(r.status, 0, (r.stdout + r.stderr).split("\n").filter((l) => /not ok|error|Error|expected|actual/.test(l)).slice(0, 30).join("\n"));
      });
    }
  return { PLUGIN, SCRIPTS: scriptsOf(PLUGIN) };
};
