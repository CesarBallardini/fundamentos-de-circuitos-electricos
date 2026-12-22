function problema_de_practica_7_3()
  % Problema de práctica 7.3 (Alexander y Sadiku, 3.ª ed., sección 7.3, p. 263): inductor con una fuente controlada.
  % Figura 7.15: 1/6 H (i hacia abajo), 3 Ω (vx) hasta el nodo a; de a, 1 Ω con la fuente 2vx y 5 Ω. i(0) = 5 A.
  % Respuesta del libro: i = 5e^(−53t) A, vx = −15e^(−53t) V.
  L = 1/6; i0 = 5;
  v1 = 1;   % fuente de prueba en lugar del inductor
  va = (v1 / 3 + 2 * v1) / (1/3 + 1 + 2 + 1/5);   % LCK en a, con vx = v1 − va
  i = (va - v1) / 3;   % la corriente que baja por el inductor
  R_eq = -v1 / i;
  tau = L / R_eq;
  printf('R_eq = %.6g Ω\n', R_eq);
  printf('τ = %.6g s\n', tau);
  printf('vx(0) = %.6g V\n', -3 * i0);
  printf('i(10 ms) = %.6g A\n', i0 * exp(-10e-3 / tau));
end
