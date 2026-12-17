---

icon:icon:  lucide/braces
title: Markdown Syntax
description: markdown Beschreibung A Markdown file can include a description that is added to the HTML head meta tags of a page

---

# Markdown in 5min

## Headers

```
# H1 Header
## H2 Header
### H3 Header
#### H4 Header
##### H5 Header
###### H6 Header
```

## Text formatting

```
**bold text**
*italic text*
***bold and italic***
~~strikethrough~~
`inline code`
```

## Links and images

```

[Seitenende]:[testde]

[Ingeneurbüro]: ("https://ibwa.synology.me")
[Link with title]: (https://example.com "Hover title")
![Alt text]:(image.jpg)
![Image with title]:(image.jpg "Image title")
[Hover me]:[example]

```

[Seitenende]:[testde]

[Ingeneurbüro]: ("https://ibwa.synology.me")
[Link with title]: (https://example.com "Hover title")
![Alt text]:(image.jpg)
![Image with title]:(image.jpg "Image title")
[Hover me]:[example]


## Lists

```
Unordered:

- Item 1
- Item 2
    - Nested item

Ordered:

1. First item
2. Second item
3. Third item
```

## Blockquotes

```
> This is a blockquote
> Multiple lines
>> Nested quote
```

## Code blocks

````
```javascript
function hello() {
  console.log("Hello, world!");
}
```
````

## Tables

```
| Header 1 | Header 2 | Header 3 |
|----------|----------|----------|
| Row 1    | Data     | Data     |
| Row 2    | Data     | Data     |
```

## Horizontal rule

```
---
or
***
or
___
```

## Task lists

```
- [x] Completed task
- [ ] Incomplete task
- [ ] Another task
```

## Escaping characters

```
Use backslash to escape: \* \_ \# \`
```

## Line breaks

```
End a line with two spaces  
to create a line break.

Or use a blank line for a new paragraph.
```
You can customize a diagra

``` mermaid

---
config:
  theme: base
  themeVariables:
    pie1: "#4051b5"
    pie2: "#00897b"
    pie3: "#d81b60"
  pie:
    legendPosition: bottom
    
---
pie showData
  "Reference" : 50
  "Guides" : 35
  "Examples" : 15
```
# Bilder

Image with caption

<figure markdown="span">

![Image title](https://dummyimage.com/600x400/){ width="300" }

<figcaption>Image caption</figcaption>

</figure>

![Image title](https://dummyimage.com/600x400/){ loading=lazy }


[testde]: https://ibwa.synology.me
