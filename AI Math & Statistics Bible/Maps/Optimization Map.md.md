# Optimization

```mermaid
graph TD

CostFunction --> GradientDescent

GradientDescent --> LearningRate

GradientDescent --> Momentum

Momentum --> Adam

Adam --> NeuralNetwork

```