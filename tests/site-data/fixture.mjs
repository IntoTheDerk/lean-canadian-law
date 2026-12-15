// Registry and lift stages move daily. Keep lifecycle tests independent of live data.
import { copyFileSync, mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { pathToFileURL } from "node:url";

export function fixture(dir) {
  for (const name of ["docs", "tools", "results"]) mkdirSync(join(dir, name));
  const write = (name, value) => writeFileSync(join(dir,name), JSON.stringify(value));
  write("results/counts.json", {});
  write("docs/judgement-queue.json", { items: [] });
  write("tools/federal-picture.json", { blockStages: { "ita-cwb": "logic-lifted" } });
  const done = ["bia-surplus-income", "oas-pension-eligibility-amount", "ita-cwb",
    "cc-parties-defences", "cc-murder-manslaughter"];
  const ids = [...done, "cpp-adjustments-admin", "ei-self-employed-fishing"];
  write("docs/rules-blocks.json", { blocks: ids.map(id => ({
    id, title: id, act: "Test", status: done.includes(id) ? "done" : "unclaimed"
  })) });
  const dest = join(dir,"tools/make-site-data.mjs");
  copyFileSync(new URL("../../tools/make-site-data.mjs", import.meta.url), dest);
  return pathToFileURL(dest).href;
}
