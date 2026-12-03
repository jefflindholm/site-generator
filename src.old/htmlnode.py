class HTMLNode:
    def __init__(self, tag: str = None, value: str = None, children: list[HTMLNode] = None, props: dict[str, str] = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self) -> str:
        raise NotImplemented()

    def props_to_html(self) -> str:
        html = ""
        if not self.props:
            return html
        
        for key in self.props:
            html += f" {key}=\"{self.props[key]}\""
        return html

    def __repr__(self) -> str:
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"


class LeafNode(HTMLNode):
    def __init__(self, tag, value, props = None):
        super().__init__(tag, value, None, props)
        if value == None:
            raise ValueError("LeafNodes must have a value")

    def to_html(self):
        if not self.tag:
            return self.value
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        return f"LeafNode({self.tag}, {self.value}, {self.props})"


class ParentNode(HTMLNode):
    def __init__(self, tag, children, props = None):
        super().__init__(tag, None, children, props)
        if not tag:
            raise ValueError("ParentNodes must have a tag")
        if not children:
            raise ValueError("ParentNodes must by definition have children")

    def to_html(self):
        html = f"<{self.tag}{self.props_to_html()}>"
        for child in self.children:
            html += f"{child.to_html()}"
        html += f"</{self.tag}>"
        return html