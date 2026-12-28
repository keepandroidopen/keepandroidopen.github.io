---
title: "Add the campaign banner to your site"
description: "Show visitors how Google’s plans for Android affect the apps they can install."
lang: en
---

The Keep Android Open banner shows [when Google plans to expand developer verification](/faq/#datechange) and links to the campaign. It uses the language of your page. If you haven’t set a language, it uses the visitor’s browser language.

## Add the banner

Add this script after the opening `body` tag to display the banner across the top of your page. When we update the message, visitors see the change the next time their browser loads the updated script.

```html
<script src="https://keepandroidopen.org/banner.js"></script>
```
<script src="/banner.js"></script>

## Query parameters

To customize the banner, add query parameters to the script URL.

| Parameter | Values | Default | Description |
|-----------|--------|---------|-------------|
| `lang` | `en`, `fr`, `de`, `es`, … | Page or browser language | Set the banner language. |
| `id` | An element ID | Start of `<body>` | Place the banner inside the element with this ID. |
| `size` | `normal`, `mini`, `minimal` | `normal` | Use `mini` or `minimal` for a compact banner. |
| `link` | Any URL, or `none` | `https://keepandroidopen.org` | Choose where the link goes. Use `none` to remove the link. |
| `hidebutton` | `on`, `off` | `on` | Show or hide the close button. When visitors close the banner, their browser hides it on your site for 30 days. |
| `animation` | `on`, `off` | `on` | Turn the pulsing border on or off. |

## Examples

### Show a small banner in French

```html
<div id="my-banner"></div>
<script src="https://keepandroidopen.org/banner.js?lang=fr&size=mini&id=my-banner"></script>
```

<div id="my-banner"></div>
<script src="/banner.js?lang=fr&size=mini&id=my-banner"></script>

---

### Link to your own page and hide the close button

```html
<script src="https://keepandroidopen.org/banner.js?link=https://example.com/android&hidebutton=off"></script>
```

<div id="my-banner-custom"></div>
<script src="/banner.js?link=https://example.com/android&hidebutton=off&size=mini&id=my-banner-custom"></script>

---

### Use the minimal banner without animation

```html
<script src="https://keepandroidopen.org/banner.js?size=minimal&animation=off"></script>
```
<div id="my-banner-minimal"></div>
<script src="/banner.js?size=minimal&animation=off&id=my-banner-minimal"></script>

## Source

View the [banner source code on GitHub](https://github.com/keepandroidopen/keepandroidopen.github.io/blob/main/public/banner.js).
