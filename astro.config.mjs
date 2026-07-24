// @ts-check
import { defineConfig } from "astro/config";
import mdx from "@astrojs/mdx";
import sitemap from "@astrojs/sitemap";
import tailwind from "@astrojs/tailwind";

// https://astro.build/config
export default defineConfig({
  output: "static",
  site: "https://<lamashtu7>.github.io",
  base: "/<REPO_ADIN>/", // Örnek: "/authopsy/" (Eğer repo adın kullanıcı adınla aynıysa bu satırı silebilirsin)
  integrations: [mdx(), sitemap(), tailwind()],
  markdown: {
    shikiConfig: {
      theme: "github-dark-high-contrast",
    },
  },
});