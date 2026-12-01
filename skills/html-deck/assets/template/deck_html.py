"""Read the authored deck markup for the builder and the installed checker."""

from html.parser import HTMLParser


VOID = set("area base br col embed hr img input link meta param source track wbr".split())


class Element:
    def __init__(self, tag, attrs=()):
        self.tag = tag
        self.attrs = {key: value or "" for key, value in attrs}
        self.classes = set(self.attrs.get("class", "").split())
        self.content = []

    def elements(self, stop_class=None):
        yield self
        if self.tag != "template":
            for item in self.content:
                if isinstance(item, Element) and stop_class not in item.classes:
                    yield from item.elements(stop_class)

    def text(self):
        return "".join(item if isinstance(item, str) else item.text()
                       for item in self.content
                       if isinstance(item, str) or item.tag not in {"style", "script", "template"})


class Document(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.root = Element("")
        self.stack = [self.root]
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        element = Element(tag, attrs)
        self.stack[-1].content.append(element)
        if tag not in VOID:
            self.stack.append(element)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].content.append(Element(tag, attrs))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        self.stack[-1].content.append(data)

    def slides(self):
        return [el for el in self.root.elements() if "slide" in el.classes]


def slide_errors(slides):
    if not slides:
        yield "没有幻灯片（.slide）"
    for i, slide in enumerate(slides, 1):
        notes = next((el for el in slide.elements(stop_class="slide") if "notes" in el.classes), None)
        if notes is None or notes.tag != "aside" or not notes.text().strip():
            name = slide.attrs.get("data-title") or f"#{i}"
            yield f"第 {i} 页「{name}」：没有非空的 aside.notes"
