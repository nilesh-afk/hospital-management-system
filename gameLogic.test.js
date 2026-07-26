import test from "node:test";
import assert from "node:assert/strict";

import {
  createInitialState,
  findFoodPosition,
  queueDirection,
  stepGame
} from "../src/gameLogic.js";

test("moves the snake one cell in the queued direction", () => {
  const initial = {
    ...createInitialState({ rows: 6, columns: 6 }),
    snake: [
      { row: 2, col: 2 },
      { row: 2, col: 1 }
    ],
    direction: "right",
    queuedDirection: "down",
    status: "running",
    food: { row: 0, col: 0 }
  };

  const next = stepGame(initial);
  assert.deepEqual(next.snake, [
    { row: 3, col: 2 },
    { row: 2, col: 2 }
  ]);
});

test("grows the snake and increments score after eating food", () => {
  const initial = {
    ...createInitialState({ rows: 6, columns: 6 }),
    snake: [{ row: 2, col: 2 }],
    direction: "right",
    queuedDirection: "right",
    status: "running",
    food: { row: 2, col: 3 },
    score: 0
  };

  const next = stepGame(initial, () => 0);

  assert.equal(next.score, 1);
  assert.equal(next.snake.length, 2);
  assert.deepEqual(next.snake[0], { row: 2, col: 3 });
  assert.notDeepEqual(next.food, { row: 2, col: 3 });
});

test("marks the game over on wall collision", () => {
  const initial = {
    ...createInitialState({ rows: 4, columns: 4 }),
    snake: [{ row: 0, col: 2 }],
    direction: "up",
    queuedDirection: "up",
    status: "running",
    food: { row: 3, col: 3 }
  };

  const next = stepGame(initial);
  assert.equal(next.status, "game-over");
});

test("rejects reversing direction when the snake has more than one segment", () => {
  const initial = {
    ...createInitialState({ rows: 5, columns: 5 }),
    snake: [
      { row: 2, col: 2 },
      { row: 2, col: 1 }
    ],
    direction: "right",
    queuedDirection: "right"
  };

  const next = queueDirection(initial, "left");
  assert.equal(next.queuedDirection, "right");
});

test("spawns food only on open cells", () => {
  const food = findFoodPosition(
    {
      rows: 2,
      columns: 2,
      snake: [
        { row: 0, col: 0 },
        { row: 0, col: 1 },
        { row: 1, col: 0 }
      ]
    },
    () => 0
  );

  assert.deepEqual(food, { row: 1, col: 1 });
});

test("allows moving into the tail cell when the tail also moves away", () => {
  const initial = {
    ...createInitialState({ rows: 4, columns: 4 }),
    snake: [
      { row: 1, col: 1 },
      { row: 1, col: 2 },
      { row: 2, col: 2 },
      { row: 2, col: 1 }
    ],
    direction: "down",
    queuedDirection: "down",
    status: "running",
    food: { row: 0, col: 0 }
  };

  const next = stepGame(initial);

  assert.equal(next.status, "running");
  assert.deepEqual(next.snake, [
    { row: 2, col: 1 },
    { row: 1, col: 1 },
    { row: 1, col: 2 },
    { row: 2, col: 2 }
  ]);
});
