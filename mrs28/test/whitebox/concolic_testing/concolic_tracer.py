import z3

class ConcolicTracer:
    def __init__(self):
        self.path = []

    def record(self, concrete_result, symbolic_condition):
        #checking if the concrete execution took the true branch
        if concrete_result:
            self.path.append(symbolic_condition)
        else:
            self.path.append(z3.Not(symbolic_condition))
        #returning the concrete resut to preserve normal execution
        return concrete_result

    def solve(self, branch_index):
        #making a z3 solver to solve the cymbolic path condition
        solver = z3.Solver()
        for condition in self.path[:branch_index]:
            solver.add(condition)
        solver.add(z3.Not(self.path[branch_index]))
        #checking if the modified path conditions are satisfiable
        if solver.check() == z3.sat:
            return solver.model()
        return None

    def reset(self):
        #clearing the recorded path conditions
        self.path.clear()

class ConcolicInt(int):
    def __new__(cls, concrete_value, symbolic_value, tracer):
        #making an integer that has a concrete value
        obj = super().__new__(cls, concrete_value)
        obj.symbolic_value = symbolic_value
        obj.tracer = tracer
        return obj

    def __lt__(self, other):
        #doing the concrete less than comparison
        concrete_result = int(self) < other
        symbolic_condition = self.symbolic_value < other
        return self.tracer.record(concrete_result, symbolic_condition)

    def __gt__(self, other):
        #performing the conrete greater than comparison
        concrete_result = int(self) > other
        symbolic_condition = self.symbolic_value > other
        return self.tracer.record(concrete_result, symbolic_condition)

    def __le__(self, other):
        #performing the oncrete less than or equal to comparison
        concrete_result = int(self) <= other
        symbolic_condition = self.symbolic_value <= other
        return self.tracer.record(concrete_result, symbolic_condition)

class ConcolicStr(str):
    def __new__(cls, concrete_value, symbolic_value, tracer):
        #making a string that contains the concrete value
        obj = super().__new__(cls, concrete_value)
        obj.symbolic_value = symbolic_value
        obj.tracer = tracer
        return obj

    def strip(self):
        #getting rid of any whitespace
        concrete_result = super().strip()
        return ConcolicStr(concrete_result, self.symbolic_value, self.tracer)

    def symbolic_length(self):
        #returning the conrete and cymbolic string lengths
        return ConcolicInt(len(self), self.symbolic_value, self.tracer)

class ConcolicText(str):
    def __new__(cls, concrete_value, symbolic_value, tracer):
        obj= super().__new__(cls, concrete_value)
        obj.symbolic_value = symbolic_value
        obj.tracer = tracer
        return obj

    def __ne__(self, other):
        concrete_result = str(self) != other
        symbolic_condition = self.symbolic_value != other
        return self.tracer.record(concrete_result, symbolic_condition)

    #recording symbolic string equality comparisons
    def __eq__(self, other):
        concrete_result = str(self) == other
        symbolic_condition = self.symbolic_value == other
        return self.tracer.record(concrete_result, symbolic_condition)