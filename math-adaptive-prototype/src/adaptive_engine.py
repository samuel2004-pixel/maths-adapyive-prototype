import torch
import torch.nn as nn

class AdaptiveModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.model = nn.Sequential(
            nn.Linear(2, 8),
            nn.ReLU(),
            nn.Linear(8, 1),
            nn.Sigmoid()
        )

    def forward(self, x):
        return self.model(x)

class AdaptiveEngine:
    def __init__(self):
        self.model = AdaptiveModel()
        self.optimizer = torch.optim.Adam(self.model.parameters(), lr=0.01)
        self.loss_fn = nn.BCELoss()

    def train_step(self, correct, time_taken):
        x = torch.tensor([[correct, time_taken]], dtype=torch.float32)
        y = torch.tensor([[correct]], dtype=torch.float32)

        pred = self.model(x)
        loss = self.loss_fn(pred, y)

        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()

    def decide_difficulty(self, correct, time_taken, current):
        x = torch.tensor([[correct, time_taken]], dtype=torch.float32)
        prob = self.model(x).item()

        if prob > 0.7:
            return "hard" if current == "medium" else "medium"
        if prob < 0.4:
            return "easy"
        return current
