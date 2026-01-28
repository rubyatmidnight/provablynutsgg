const games = {
  dice: {
    title: "Dice",
    endpoint: "/api/dice",
    fields: [],
  },
  keno: {
    title: "Keno",
    endpoint: "/api/keno",
    fields: [],
  },
  mines: {
    title: "Mines",
    endpoint: "/api/mines",
    fields: [
      { name: "mines", label: "Mines", type: "number", value: 3, min: 1 },
    ],
  },
  roulette: {
    title: "Roulette",
    endpoint: "/api/roulette",
    fields: [],
  },
  target: {
    title: "Target",
    endpoint: "/api/target",
    fields: [
      { name: "houseEdge", label: "House edge", type: "number", value: 0.02, step: 0.001 },
    ],
  },
  plinko: {
    title: "Plinko",
    endpoint: "/api/plinko",
    fields: [
      {
        name: "risk",
        label: "Risk",
        type: "select",
        value: "low",
        options: ["low", "medium", "high"],
      },
      { name: "rows", label: "Rows", type: "number", value: 8, min: 8, max: 16 },
    ],
  },
  tower: {
    title: "Tower",
    endpoint: "/api/tower",
    fields: [
      {
        name: "difficulty",
        label: "Difficulty",
        type: "select",
        value: "Easy",
        options: ["Easy", "Medium", "Hard"],
      },
      { name: "levels", label: "Levels", type: "number", value: 8, min: 1 },
    ],
  },
  chicken: {
    title: "Chicken",
    endpoint: "/api/chicken",
    fields: [
      {
        name: "difficulty",
        label: "Difficulty",
        type: "select",
        value: "EASY",
        options: ["EASY", "MEDIUM", "HARD", "EXPERT"],
      },
    ],
  },
  darts: {
    title: "Darts",
    endpoint: "/api/darts",
    fields: [],
  },
  hilo: {
    title: "Hi-Lo",
    endpoint: "/api/hilo",
    fields: [
      { name: "limit", label: "Limit", type: "number", value: 52, min: 1 },
    ],
  },
};

const baseFields = [
  { name: "serverSeed", label: "Server seed", type: "text", value: "server_seed" },
  { name: "clientSeed", label: "Client seed", type: "text", value: "client_seed" },
  { name: "nonce", label: "Nonce", type: "number", value: 0, min: 0 },
];

function createField(field) {
  const wrapper = document.createElement("div");
  wrapper.className = "field";

  const label = document.createElement("label");
  label.textContent = field.label;
  label.setAttribute("for", field.name);

  let input;
  if (field.type === "select") {
    input = document.createElement("select");
    field.options.forEach((optionValue) => {
      const option = document.createElement("option");
      option.value = optionValue;
      option.textContent = optionValue;
      if (optionValue === field.value) {
        option.selected = true;
      }
      input.appendChild(option);
    });
  } else {
    input = document.createElement("input");
    input.type = field.type;
    input.value = field.value;
    if (field.min !== undefined) {
      input.min = field.min;
    }
    if (field.max !== undefined) {
      input.max = field.max;
    }
    if (field.step !== undefined) {
      input.step = field.step;
    }
  }

  input.id = field.name;
  input.name = field.name;

  wrapper.appendChild(label);
  wrapper.appendChild(input);
  return wrapper;
}

function getGameKey() {
  const params = new URLSearchParams(window.location.search);
  return params.get("game") || "dice";
}

function buildForm() {
  const gameKey = getGameKey();
  const game = games[gameKey] || games.dice;
  document.getElementById("title").textContent = `${game.title} Verifier`;

  const formGrid = document.getElementById("formGrid");
  formGrid.innerHTML = "";

  baseFields.concat(game.fields).forEach((field) => {
    formGrid.appendChild(createField(field));
  });

  return game;
}

async function verify(game) {
  const payload = {};
  baseFields.concat(game.fields).forEach((field) => {
    const value = document.getElementById(field.name).value;
    payload[field.name] = field.type === "number" ? Number(value) : value;
  });

  const response = await fetch(game.endpoint, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const result = await response.json();
  return result;
}

const verifyButton = document.getElementById("verifyButton");
const result = document.getElementById("result");
const game = buildForm();

verifyButton.addEventListener("click", async () => {
  verifyButton.disabled = true;
  result.textContent = "Result: ...";
  try {
    const data = await verify(game);
    result.textContent = `Result: ${JSON.stringify(data, null, 2)}`;
  } catch (error) {
    result.textContent = `Result: ${error}`;
  } finally {
    verifyButton.disabled = false;
  }
});
