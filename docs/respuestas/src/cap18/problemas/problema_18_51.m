function problema_18_51()
  % Problema 18.51 (Alexander y Sadiku, 3.ª ed., sección 18.4): energía disipada en un RL serie.
  % 10e^(−t)u(t) V sobre 2 Ω en serie con 1 H; energía disipada en el resistor.
  % Planteo: I = 10/((1 + jω)(2 + jω)), i = 10(e^(−t) − e^(−2t))u(t); W = 2 ∫ i² dt = 200(½ − ⅔ + ¼) = 50/3.
  R = 2;                     % Ω
  p = [-1 -2];               % polos de I(s) = 10/((s + 1)(s + 2))
  k = 10 ./ [p(1) - p(2), p(2) - p(1)];   % i = Σ k e^(pt)
  W = R * sum(sum((k.' * k) ./ -(p.' + p)));
  printf('W = %.6g J\n', W);
end
