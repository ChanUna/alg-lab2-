import sys
from typing import Optional, List, Tuple, Any
from enum import Enum
import random


# ==================== BST (Бинарное дерево поиска) ====================

class Node:
    def __init__(self, value: int, level: int = 0):
        self.value = value
        self.left: Optional['Node'] = None
        self.right: Optional['Node'] = None
        self.height = 1
        self.level = level
        self.size = 1


class BST:
    def __init__(self):
        self.root: Optional[Node] = None

    def _height(self, node: Optional[Node]) -> int:
        if node is None:
            return 0
        return node.height

    def create_node(self, value: int, level: int = 0) -> Node:
        return Node(value, level)

    def insert(self, value: int, level: int = 0) -> Optional[Node]:
        self.root = self._insert(self.root, value, level)
        return self.root

    def _insert(self, node: Optional[Node], value: int, level: int) -> Optional[Node]:
        if node is None:
            return self.create_node(value, level)

        if value < node.value:
            node.left = self._insert(node.left, value, level + 1)
        elif value > node.value:
            node.right = self._insert(node.right, value, level + 1)
        else:
            return node  # Дубликаты не разрешены

        node.height = 1 + max(self._height(node.left), self._height(node.right))
        return node

    def search_node(self, value: int) -> Tuple[Optional[Node], Optional[Node]]:
        """Возвращает (узел, родитель)"""
        return self._search_node(self.root, value, None)

    def _search_node(self, node: Optional[Node], value: int, parent: Optional[Node]) -> Tuple[
        Optional[Node], Optional[Node]]:
        if node is None:
            return None, parent

        if value == node.value:
            return node, parent

        if value < node.value:
            return self._search_node(node.left, value, node)
        else:
            return self._search_node(node.right, value, node)

    def max_node(self, node: Optional[Node] = None) -> Optional[Node]:
        if node is None:
            node = self.root
        if node is None:
            return None

        current = node
        while current.right is not None:
            current = current.right
        return current

    def min_node(self, node: Optional[Node] = None) -> Optional[Node]:
        if node is None:
            node = self.root
        if node is None:
            return None

        current = node
        while current.left is not None:
            current = current.left
        return current

    def delete_node(self, node_to_delete: Node, parent: Optional[Node]) -> None:
        if node_to_delete is None:
            return

        # Случай 1: Листовой узел
        if node_to_delete.left is None and node_to_delete.right is None:
            if parent is None:  # Удаление корня
                self.root = None
            elif parent.left == node_to_delete:
                parent.left = None
            else:
                parent.right = None

        # Случай 2: Узел только с левым потомком
        elif node_to_delete.left is not None and node_to_delete.right is None:
            if parent is None:  # Удаление корня
                self.root = node_to_delete.left
            elif parent.left == node_to_delete:
                parent.left = node_to_delete.left
            else:
                parent.right = node_to_delete.left

        # Случай 3: Узел только с правым потомком
        elif node_to_delete.left is None and node_to_delete.right is not None:
            if parent is None:  # Удаление корня
                self.root = node_to_delete.right
            elif parent.left == node_to_delete:
                parent.left = node_to_delete.right
            else:
                parent.right = node_to_delete.right

        # Случай 4: Узел с двумя потомками
        else:
            # Находим предшественника (максимум в левом поддереве)
            predecessor_parent = node_to_delete
            predecessor = node_to_delete.left

            while predecessor.right is not None:
                predecessor_parent = predecessor
                predecessor = predecessor.right

            # Заменяем значение
            node_to_delete.value = predecessor.value

            # Удаляем предшественника
            if predecessor_parent.left == predecessor:
                predecessor_parent.left = predecessor.left
            else:
                predecessor_parent.right = predecessor.left

        # Обновляем высоты
        if self.root is not None:
            self._update_heights(self.root)

    def _update_heights(self, node: Optional[Node]) -> None:
        if node is None:
            return

        self._update_heights(node.left)
        self._update_heights(node.right)
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    def pre_order(self, node: Optional[Node] = None) -> List[int]:
        if node is None:
            node = self.root
        result = []
        self._pre_order(node, result)
        return result

    def _pre_order(self, node: Optional[Node], result: List[int]) -> None:
        if node is None:
            return
        result.append(node.value)
        self._pre_order(node.left, result)
        self._pre_order(node.right, result)

    def in_order(self, node: Optional[Node] = None) -> List[int]:
        if node is None:
            node = self.root
        result = []
        self._in_order(node, result)
        return result

    def _in_order(self, node: Optional[Node], result: List[int]) -> None:
        if node is None:
            return
        self._in_order(node.left, result)
        result.append(node.value)
        self._in_order(node.right, result)

    def post_order(self, node: Optional[Node] = None) -> List[int]:
        if node is None:
            node = self.root
        result = []
        self._post_order(node, result)
        return result

    def _post_order(self, node: Optional[Node], result: List[int]) -> None:
        if node is None:
            return
        self._post_order(node.left, result)
        self._post_order(node.right, result)
        result.append(node.value)

    def bfs(self) -> List[List[int]]:
        """Поиск в ширину с возвратом уровней"""
        if self.root is None:
            return []

        result = []
        queue = [self.root]

        while queue:
            level_size = len(queue)
            level_values = []

            for _ in range(level_size):
                node = queue.pop(0)
                level_values.append(node.value)

                if node.left is not None:
                    queue.append(node.left)
                if node.right is not None:
                    queue.append(node.right)

            result.append(level_values)

        return result

    def print_tree(self, node: Optional[Node] = None, prefix: str = "", is_left: bool = True) -> None:
        if node is None:
            node = self.root

        if node.right is not None:
            self.print_tree(node.right, prefix + ("│   " if is_left else "    "), False)

        print(prefix + ("└── " if is_left else "┌── ") + f"{node.value}({node.height})")

        if node.left is not None:
            self.print_tree(node.left, prefix + ("    " if is_left else "│   "), True)

    def print_node(self, node: Node, detailed: bool = False) -> None:
        if node is None:
            print("Null")
            return

        print(f"Значение {node.value}, Уровень {node.level}, Высота {node.height}")

        if detailed:
            print("Правый:")
            self.print_node(node.right) if node.right else print("Null")
            print("Левый:")
            self.print_node(node.left) if node.left else print("Null")

    def free_tree(self) -> None:
        self.root = None  # Сборщик мусора Python сам освободит память


# ==================== AVL Дерево ====================

class AVLTree(BST):
    def __init__(self):
        super().__init__()

    def _get_balance(self, node: Optional[Node]) -> int:
        if node is None:
            return 0
        return self._height(node.left) - self._height(node.right)

    def _right_rotate(self, y: Node) -> Node:
        x = y.left
        T2 = x.right

        # Выполняем вращение
        x.right = y
        y.left = T2

        # Обновляем высоты
        y.height = 1 + max(self._height(y.left), self._height(y.right))
        x.height = 1 + max(self._height(x.left), self._height(x.right))

        return x

    def _left_rotate(self, x: Node) -> Node:
        y = x.right
        T2 = y.left

        # Выполняем вращение
        y.left = x
        x.right = T2

        # Обновляем высоты
        x.height = 1 + max(self._height(x.left), self._height(x.right))
        y.height = 1 + max(self._height(y.left), self._height(y.right))

        return y

    def insert(self, value: int, level: int = 0) -> Optional[Node]:
        self.root = self._insert_avl(self.root, value, level)
        return self.root

    def _insert_avl(self, node: Optional[Node], value: int, level: int) -> Optional[Node]:
        # Стандартная вставка BST
        if node is None:
            return self.create_node(value, level)

        if value < node.value:
            node.left = self._insert_avl(node.left, value, level + 1)
        elif value > node.value:
            node.right = self._insert_avl(node.right, value, level + 1)
        else:
            return node  # Дубликаты не разрешены

        # Обновляем высоту
        node.height = 1 + max(self._height(node.left), self._height(node.right))

        # Получаем коэффициент баланса
        balance = self._get_balance(node)

        # Лево-левый случай
        if balance > 1 and value < node.left.value:
            return self._right_rotate(node)

        # Право-правый случай
        if balance < -1 and value > node.right.value:
            return self._left_rotate(node)

        # Лево-правый случай
        if balance > 1 and value > node.left.value:
            node.left = self._left_rotate(node.left)
            return self._right_rotate(node)

        # Право-левый случай
        if balance < -1 and value < node.right.value:
            node.right = self._right_rotate(node.right)
            return self._left_rotate(node)

        return node

    def _balance_tree(self, node: Optional[Node]) -> Optional[Node]:
        if node is None:
            return None

        # Балансируем поддеревья
        node.left = self._balance_tree(node.left)
        node.right = self._balance_tree(node.right)

        # Обновляем высоту
        node.height = 1 + max(self._height(node.left), self._height(node.right))

        # Получаем коэффициент баланса
        balance = self._get_balance(node)

        # LL случай
        if balance > 1 and self._get_balance(node.left) >= 0:
            return self._right_rotate(node)

        # LR случай
        if balance > 1 and self._get_balance(node.left) < 0:
            node.left = self._left_rotate(node.left)
            return self._right_rotate(node)

        # RR случай
        if balance < -1 and self._get_balance(node.right) <= 0:
            return self._left_rotate(node)

        # RL случай
        if balance < -1 and self._get_balance(node.right) > 0:
            node.right = self._right_rotate(node.right)
            return self._left_rotate(node)

        return node

    def delete_node_avl(self, node_to_delete: Node, parent: Optional[Node]) -> None:
        # Сначала удаляем по логике BST
        super().delete_node(node_to_delete, parent)

        # Затем балансируем дерево
        if self.root is not None:
            self.root = self._balance_tree(self.root)


# ==================== Красно-черное дерево ====================

class Color(Enum):
    RED = 0
    BLACK = 1


class NodeRBT:
    def __init__(self, value: int, color: Color = Color.RED):
        self.value = value
        self.color = color
        self.left: Optional['NodeRBT'] = None
        self.right: Optional['NodeRBT'] = None
        self.parent: Optional['NodeRBT'] = None


class RedBlackTree:
    def __init__(self):
        # NIL дозорный узел
        self.NIL = NodeRBT(-1, Color.BLACK)
        self.NIL.left = None
        self.NIL.right = None
        self.NIL.parent = None

        self.root = self.NIL

    def _is_nil(self, node: NodeRBT) -> bool:
        return node == self.NIL

    def create_node(self, value: int) -> NodeRBT:
        node = NodeRBT(value, Color.RED)
        node.left = self.NIL
        node.right = self.NIL
        node.parent = self.NIL
        return node

    def _left_rotate(self, x: NodeRBT) -> None:
        y = x.right
        x.right = y.left

        if y.left != self.NIL:
            y.left.parent = x

        y.parent = x.parent

        if x.parent == self.NIL:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y

        y.left = x
        x.parent = y

    def _right_rotate(self, y: NodeRBT) -> None:
        x = y.left
        y.left = x.right

        if x.right != self.NIL:
            x.right.parent = y

        x.parent = y.parent

        if y.parent == self.NIL:
            self.root = x
        elif y == y.parent.left:
            y.parent.left = x
        else:
            y.parent.right = x

        x.right = y
        y.parent = x

    def _fix_insert(self, node: NodeRBT) -> None:
        while node.parent.color == Color.RED:
            if node.parent == node.parent.parent.left:
                uncle = node.parent.parent.right

                if uncle.color == Color.RED:
                    # Случай 1: Дядя красный
                    node.parent.color = Color.BLACK
                    uncle.color = Color.BLACK
                    node.parent.parent.color = Color.RED
                    node = node.parent.parent
                else:
                    if node == node.parent.right:
                        # Случай 2: Узел - правый потомок
                        node = node.parent
                        self._left_rotate(node)

                    # Случай 3: Узел - левый потомок
                    node.parent.color = Color.BLACK
                    node.parent.parent.color = Color.RED
                    self._right_rotate(node.parent.parent)
            else:
                uncle = node.parent.parent.left

                if uncle.color == Color.RED:
                    # Случай 1: Дядя красный
                    node.parent.color = Color.BLACK
                    uncle.color = Color.BLACK
                    node.parent.parent.color = Color.RED
                    node = node.parent.parent
                else:
                    if node == node.parent.left:
                        # Случай 2: Узел - левый потомок
                        node = node.parent
                        self._right_rotate(node)

                    # Случай 3: Узел - правый потомок
                    node.parent.color = Color.BLACK
                    node.parent.parent.color = Color.RED
                    self._left_rotate(node.parent.parent)

            if node == self.root:
                break

        self.root.color = Color.BLACK

    def insert(self, value: int) -> None:
        new_node = self.create_node(value)
        y = self.NIL
        x = self.root

        # Находим позицию для нового узла
        while x != self.NIL:
            y = x
            if new_node.value < x.value:
                x = x.left
            else:
                x = x.right

        new_node.parent = y

        if y == self.NIL:
            self.root = new_node
        elif new_node.value < y.value:
            y.left = new_node
        else:
            y.right = new_node

        self._fix_insert(new_node)

    def search(self, value: int) -> Optional[NodeRBT]:
        node = self.root

        while node != self.NIL and node.value != value:
            if value < node.value:
                node = node.left
            else:
                node = node.right

        return node if node != self.NIL else None

    def _transplant(self, u: NodeRBT, v: NodeRBT) -> None:
        if u.parent == self.NIL:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v

        v.parent = u.parent

    def _minimum(self, node: NodeRBT) -> NodeRBT:
        while node.left != self.NIL:
            node = node.left
        return node

    def _fix_delete(self, x: NodeRBT) -> None:
        while x != self.root and x.color == Color.BLACK:
            if x == x.parent.left:
                w = x.parent.right

                if w.color == Color.RED:
                    w.color = Color.BLACK
                    x.parent.color = Color.RED
                    self._left_rotate(x.parent)
                    w = x.parent.right

                if w.left.color == Color.BLACK and w.right.color == Color.BLACK:
                    w.color = Color.RED
                    x = x.parent
                else:
                    if w.right.color == Color.BLACK:
                        w.left.color = Color.BLACK
                        w.color = Color.RED
                        self._right_rotate(w)
                        w = x.parent.right

                    w.color = x.parent.color
                    x.parent.color = Color.BLACK
                    w.right.color = Color.BLACK
                    self._left_rotate(x.parent)
                    x = self.root
            else:
                w = x.parent.left

                if w.color == Color.RED:
                    w.color = Color.BLACK
                    x.parent.color = Color.RED
                    self._right_rotate(x.parent)
                    w = x.parent.left

                if w.right.color == Color.BLACK and w.left.color == Color.BLACK:
                    w.color = Color.RED
                    x = x.parent
                else:
                    if w.left.color == Color.BLACK:
                        w.right.color = Color.BLACK
                        w.color = Color.RED
                        self._left_rotate(w)
                        w = x.parent.left

                    w.color = x.parent.color
                    x.parent.color = Color.BLACK
                    w.left.color = Color.BLACK
                    self._right_rotate(x.parent)
                    x = self.root

        x.color = Color.BLACK

    def delete_node(self, z: NodeRBT) -> None:
        if z is None or z == self.NIL:
            return

        y = z
        y_original_color = y.color

        if z.left == self.NIL:
            x = z.right
            self._transplant(z, z.right)
        elif z.right == self.NIL:
            x = z.left
            self._transplant(z, z.left)
        else:
            y = self._minimum(z.right)
            y_original_color = y.color
            x = y.right

            if y.parent == z:
                x.parent = y
            else:
                self._transplant(y, y.right)
                y.right = z.right
                y.right.parent = y

            self._transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color

        if y_original_color == Color.BLACK:
            self._fix_delete(x)

    def max_node(self, node: Optional[NodeRBT] = None) -> Optional[NodeRBT]:
        if node is None:
            node = self.root

        if node == self.NIL:
            return None

        current = node
        while current.right != self.NIL:
            current = current.right

        return current

    def min_node(self, node: Optional[NodeRBT] = None) -> Optional[NodeRBT]:
        if node is None:
            node = self.root

        if node == self.NIL:
            return None

        current = node
        while current.left != self.NIL:
            current = current.left

        return current

    def pre_order(self, node: Optional[NodeRBT] = None) -> List[int]:
        if node is None:
            node = self.root
        result = []
        self._pre_order(node, result)
        return result

    def _pre_order(self, node: NodeRBT, result: List[int]) -> None:
        if node == self.NIL:
            return
        result.append(node.value)
        self._pre_order(node.left, result)
        self._pre_order(node.right, result)

    def in_order(self, node: Optional[NodeRBT] = None) -> List[int]:
        if node is None:
            node = self.root
        result = []
        self._in_order(node, result)
        return result

    def _in_order(self, node: NodeRBT, result: List[int]) -> None:
        if node == self.NIL:
            return
        self._in_order(node.left, result)
        result.append(node.value)
        self._in_order(node.right, result)

    def post_order(self, node: Optional[NodeRBT] = None) -> List[int]:
        if node is None:
            node = self.root
        result = []
        self._post_order(node, result)
        return result

    def _post_order(self, node: NodeRBT, result: List[int]) -> None:
        if node == self.NIL:
            return
        self._post_order(node.left, result)
        self._post_order(node.right, result)
        result.append(node.value)

    def height(self, node: Optional[NodeRBT] = None) -> int:
        if node is None:
            node = self.root

        if node == self.NIL:
            return 0

        left_height = self.height(node.left)
        right_height = self.height(node.right)

        return max(left_height, right_height) + 1

    def bfs(self) -> List[List[int]]:
        if self.root == self.NIL:
            return []

        result = []
        queue = [self.root]

        while queue:
            level_size = len(queue)
            level_values = []

            for _ in range(level_size):
                node = queue.pop(0)
                level_values.append(node.value)

                if node.left != self.NIL:
                    queue.append(node.left)
                if node.right != self.NIL:
                    queue.append(node.right)

            result.append(level_values)

        return result

    def print_tree(self, node: Optional[NodeRBT] = None, prefix: str = "", is_left: bool = True) -> None:
        if node is None:
            node = self.root

        if node == self.NIL:
            return

        if node.right != self.NIL:
            self.print_tree(node.right, prefix + ("│   " if is_left else "    "), False)

        color_char = 'R' if node.color == Color.RED else 'B'
        print(prefix + ("└── " if is_left else "┌── ") + f"{node.value}({color_char})")

        if node.left != self.NIL:
            self.print_tree(node.left, prefix + ("    " if is_left else "│   "), True)

    def print_node(self, node: NodeRBT, detailed: bool = False) -> None:
        if node == self.NIL or node is None:
            print("NIL")
            return

        color_char = 'R' if node.color == Color.RED else 'B'
        print(f"Значение {node.value}, Цвет {color_char}")

        if detailed:
            print("Правый:")
            self.print_node(node.right) if node.right != self.NIL else print("NIL")
            print("Левый:")
            self.print_node(node.left) if node.left != self.NIL else print("NIL")

    def free_tree(self) -> None:
        self.root = self.NIL


# ==================== Вспомогательные функции ====================

def generate_unique_keys_reservoir(n: int, min_val: int = 1, max_val: int = 1000000) -> List[int]:
    if max_val - min_val + 1 < n:
        raise ValueError("Диапазон значений слишком мал")

    result = list(range(min_val, min_val + n))
    random.seed()

    for i in range(n, max_val - min_val + 1):
        j = random.randint(0, i)
        if j < n:
            result[j] = min_val + i

    random.shuffle(result)
    return result


def generate_sorted_keys(n: int, min_val: int = 1, max_val: int = 1000000) -> List[int]:
    return list(range(min_val, min_val + n))


# ==================== Основные демонстрационные функции ====================

def work_with_bst():
    print("=" * 20 + " BST " + "=" * 20)
    bst = BST()
    values = [1, 2, 5, 3, 4, 9, 6, 7, 8, 10]

    for val in values:
        bst.insert(val)

    print("Дерево после вставок:")
    if bst.root:
        bst.print_tree()
    else:
        print("Пустое дерево")

    print("\nУдаление узла со значением 5:")
    node_to_delete, parent = bst.search_node(5)
    if node_to_delete:
        print("Узел для удаления:")
        bst.print_node(node_to_delete)
        bst.delete_node(node_to_delete, parent)

    print("\nДерево после удаления:")
    if bst.root:
        bst.print_tree()
    else:
        print("Пустое дерево")

    print("\nМаксимальный узел:")
    max_node = bst.max_node()
    if max_node:
        bst.print_node(max_node)
    else:
        print("Нет максимального узла")

    print("\nМинимальный узел:")
    min_node = bst.min_node()
    if min_node:
        bst.print_node(min_node)
    else:
        print("Нет минимального узла")

    print("\nПрямой обход (Pre-order):")
    print(" ".join(map(str, bst.pre_order())))

    print("\nЦентрированный обход (In-order):")
    print(" ".join(map(str, bst.in_order())))

    print("\nОбратный обход (Post-order):")
    print(" ".join(map(str, bst.post_order())))

    print("\nОбход в ширину (BFS):")
    bfs_result = bst.bfs()
    for i, level in enumerate(bfs_result):
        print(f"Уровень {i}: {' '.join(map(str, level))}")


def work_with_avl():
    print("\n" + "=" * 20 + " AVL " + "=" * 20)
    avl = AVLTree()
    values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    for val in values:
        avl.insert(val)

    print("Дерево после вставок:")
    if avl.root:
        avl.print_tree()
    else:
        print("Пустое дерево")

    print("\nУдаление узла со значением 3:")
    node_to_delete, parent = avl.search_node(3)
    if node_to_delete:
        print("Узел со значением 3:")
        avl.print_node(node_to_delete)
        avl.delete_node_avl(node_to_delete, parent)

    print("\nДерево после удаления 3:")
    if avl.root:
        avl.print_tree()
    else:
        print("Пустое дерево")

    print("\nУдаление узла со значением 2:")
    node_to_delete, parent = avl.search_node(2)
    if node_to_delete:
        avl.delete_node_avl(node_to_delete, parent)

    print("\nДерево после удаления 2:")
    if avl.root:
        avl.print_tree()
    else:
        print("Пустое дерево")

    print("\nМаксимальный узел:")
    max_node = avl.max_node()
    if max_node:
        avl.print_node(max_node)
    else:
        print("Нет максимального узла")

    print("\nМинимальный узел:")
    min_node = avl.min_node()
    if min_node:
        avl.print_node(min_node)
    else:
        print("Нет минимального узла")

    print("\nПрямой обход (Pre-order):")
    print(" ".join(map(str, avl.pre_order())))

    print("\nЦентрированный обход (In-order):")
    print(" ".join(map(str, avl.in_order())))

    print("\nОбратный обход (Post-order):")
    print(" ".join(map(str, avl.post_order())))

    print("\nОбход в ширину (BFS):")
    bfs_result = avl.bfs()
    for i, level in enumerate(bfs_result):
        print(f"Уровень {i}: {' '.join(map(str, level))}")


def work_with_rbt():
    print("\n" + "=" * 20 + " RBT " + "=" * 20)
    rbt = RedBlackTree()
    values = list(range(1, 16))  # от 1 до 15

    for val in values:
        rbt.insert(val)

    print("Дерево после вставок:")
    if rbt.root != rbt.NIL:
        rbt.print_tree()
    else:
        print("Пустое дерево")

    print("\nПоиск узла со значением 7:")
    node_rbt = rbt.search(10)
    if node_rbt:
        print("Узел со значением 7:")
        rbt.print_node(node_rbt)
    else:
        print("Узел не найден")

    print("\nДерево после удаления 7:")
    if node_rbt:
        rbt.delete_node(node_rbt)

    if rbt.root != rbt.NIL:
        rbt.print_tree()
    else:
        print("Пустое дерево")

    print("\nМаксимальный узел:")
    max_node = rbt.max_node()
    if max_node:
        rbt.print_node(max_node)
    else:
        print("Нет максимального узла")

    print("\nМинимальный узел:")
    min_node = rbt.min_node()
    if min_node:
        rbt.print_node(min_node)
    else:
        print("Нет минимального узла")

    print("\nПрямой обход (Pre-order):")
    print(" ".join(map(str, rbt.pre_order())))

    print("\nЦентрированный обход (In-order):")
    print(" ".join(map(str, rbt.in_order())))

    print("\nОбратный обход (Post-order):")
    print(" ".join(map(str, rbt.post_order())))

    print("\nОбход в ширину (BFS):")
    bfs_result = rbt.bfs()
    for i, level in enumerate(bfs_result):
        print(f"Уровень {i}: {' '.join(map(str, level))}")

    print(f"\nВысота дерева: {rbt.height()}")


def create_txt_files():
    """Создание файлов с данными о высотах деревьев для разных типов деревьев"""
    print("Генерация файлов с данными о высотах...")

    # Высоты BST со случайными значениями
    with open("1.txt", "w") as fout:
        for i in range(1, 100):
            bst = BST()
            values = generate_unique_keys_reservoir(i, 1, 1000000)
            for val in values:
                bst.insert(val)
            fout.write(f"{i} {bst.root.height if bst.root else 0}\n")
    print("Создан 1.txt (BST со случайными значениями)")

    # Высоты AVL со случайными значениями
    with open("2.txt", "w") as fout:
        for i in range(1, 100):
            avl = AVLTree()
            values = generate_unique_keys_reservoir(i, 1, 1000000)
            for val in values:
                avl.insert(val)
            fout.write(f"{i} {avl.root.height if avl.root else 0}\n")
    print("Создан 2.txt (AVL со случайными значениями)")

    # Высоты RBT со случайными значениями
    with open("3.txt", "w") as fout:
        for i in range(1, 100):
            rbt = RedBlackTree()
            values = generate_unique_keys_reservoir(i, 1, 1000000)
            for val in values:
                rbt.insert(val)
            fout.write(f"{i} {rbt.height()}\n")
    print("Создан 3.txt (RBT со случайными значениями)")

    # Высоты AVL с отсортированными значениями
    with open("2M.txt", "w") as fout:
        for i in range(1, 100):
            avl = AVLTree()
            values = generate_sorted_keys(i)
            for val in values:
                avl.insert(val)
            fout.write(f"{i} {avl.root.height if avl.root else 0}\n")
    print("Создан 2M.txt (AVL с отсортированными значениями)")

    # Высоты RBT с отсортированными значениями
    with open("3M.txt", "w") as fout:
        for i in range(1, 100):
            rbt = RedBlackTree()
            values = generate_sorted_keys(i)
            for val in values:
                rbt.insert(val)
            fout.write(f"{i} {rbt.height()}\n")
    print("Создан 3M.txt (RBT с отсортированными значениями)")


def main():
    work_with_bst()
    print("\n" + "=" * 50 + "\n")
    work_with_avl()
    print("\n" + "=" * 50 + "\n")
    work_with_rbt()

    # Раскомментируйте для генерации файлов с данными
    # create_txt_files()


if __name__ == "__main__":
    main()