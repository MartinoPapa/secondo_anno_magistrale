#from typing import Self

import torch
from torch.nn import Linear

class twoLayerMLP(torch.nn.Module):

    def __init__(self, input_size: int, hidden_size: int, output_size: int):
        super().__init__()
        self.input_size = input_size # M
        self.hidden_size = hidden_size # D
        self.output_size = output_size # y dim

        self.linear1 = Linear(self.input_size, self.hidden_size)
        self.linear2 = Linear(self.hidden_size, self.output_size)


    def forward(self, x):
        u = self.linear1(x) # exectue the forward pass of linear 1
        h = torch.sigmoid(u)
        v = self.linear2(h)
        return v
