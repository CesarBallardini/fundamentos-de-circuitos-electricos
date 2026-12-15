function problema_3_87()
  % Problema 3.87 (Alexander y Sadiku, 3.ª ed., sección 3.9): ganancia de un amplificador.
  % Con vs = 1 V: v1 = vs · 500/2500 y vo = −60 v1 · 400/600 (figura 3.123).
  vs = 1;   % V
  v1 = vs*500/(2e3 + 500);   % divisor de entrada
  vo = -60*v1*400/(200 + 400);   % divisor de salida
  printf('vo/vs = %.6g\n', vo/vs);
end
