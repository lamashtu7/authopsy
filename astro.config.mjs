// @ts-check
import { defineConfig } from "astro/config";
import mdx from "@astrojs/mdx";
import sitemap from "@astrojs/sitemap";
import tailwind from "@astrojs/tailwind";

// BASE_PATH ortam değişkeni (örn: custom domain için BASE_PATH=/ ) veya varsayılan GitHub reposu (/authopsy/)
const basePath = process.env.BASE_PATH !== undefined ? process.env.BASE_PATH : "/authopsy/";

// https://astro.build/config
export default defineConfig({
  output: "static",
  site: "https://lamashtu7.github.io",
  base: basePath,
  integrations: [mdx(), sitemap(), tailwind()],
  markdown: {
    shikiConfig: {
      theme: "github-dark-high-contrast",
    },
  },
});