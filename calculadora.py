import ast

class Calculadora:
    def somar(self, a, b):
        return a + b

    def subtrair(self, a, b):
        return a - b

    def multiplicar(self, a, b):
        return a * b

    def dividir(self, a, b):
        if b == 0:
            raise ValueError("Não é possível dividir por zero.")
        return a / b

    def avaliar_expressao(self, expressao):
        try:
            node = ast.parse(expressao, mode='eval').body
            return self._avaliar_no(node)
        except SyntaxError:
            raise ValueError("Expressão mal formatada.")

    def _avaliar_no(self, node):
        if isinstance(node, ast.Constant):
            return node.value
            
        elif isinstance(node, ast.UnaryOp):
            operand = self._avaliar_no(node.operand)
            if isinstance(node.op, ast.USub):  
                return -operand
            elif isinstance(node.op, ast.UAdd):
                return +operand
                
        elif isinstance(node, ast.BinOp):
            left = self._avaliar_no(node.left)
            right = self._avaliar_no(node.right)
            
            if isinstance(node.op, ast.Add):
                return self.somar(left, right)
            elif isinstance(node.op, ast.Sub):
                return self.subtrair(left, right)
            elif isinstance(node.op, ast.Mult):
                return self.multiplicar(left, right)
            elif isinstance(node.op, ast.Div):
                return self.dividir(left, right)
                
        raise ValueError("Operação não suportada.")