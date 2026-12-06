# Releasing / 发布

Run `python3 tools/build.py` (requires Pandoc). This keeps the standalone static reading site in `docs/` synchronized with Markdown. Test locally using `python3 -m http.server 8000 --directory docs`.

GitHub Pages: in the repository’s **Settings → Pages**, select **Deploy from a branch**, then **main → /docs → Save**. Verify the public homepage, language switch, and both chapter URLs before sharing. After publishing, tag the exact commit `v0.1.0` and use the matching changelog as the release notes.

Markdown 是正文源文件；修改后运行生成脚本、提交 `docs/`，再检查线上首页、语言切换和双语章节。不要把本地预览当成线上部署。
