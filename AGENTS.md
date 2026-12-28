# FDE 仓库协作约定

## 图片格式与体积

- 仓库内发布的位图使用 `.webp`，包括课程插图、文章截图、封面和二维码。新增或替换位图时，先转换，再提交最终文件。
- 照片和复杂插画优先使用有损 WebP。可以从 `cwebp -q 87 -m 5 input.jpg -o output.webp` 开始，根据细节和文件大小调整参数。二维码、透明素材和细线图优先无损，使用 `cwebp -lossless -exact input.png -o output.webp`。
- 转换后复核原始尺寸、方向、透明度和小字。二维码需要确认像素或扫码结果，动图应保留帧与时序。现有矢量图标和 SVG 资源继续以 SVG 保存。
- 同步更新 Markdown、HTML、CSS 和代码中的本地路径，核对实际文件名大小写。第三方原始链接保留原路径。
- 本地预览截图、原始导出和生成目录不纳入提交。提交前运行 `cd web && GITHUB_PAGES=true npm run build && npm run verify`，并抽查转换后的浏览器呈现。
