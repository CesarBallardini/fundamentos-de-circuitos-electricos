function problema_de_practica_7_18()
  % Problema de práctica 7.18 (Alexander y Sadiku, 3.ª ed., sección 7.8, p. 293): respuesta escalón de un RL con corriente inicial.
  % Figura 7.71: 12 A ∥ 30 Ω por un interruptor al nodo de 6 Ω; 5 Ω y 2 H (i, i(0) = 10 A) en serie desde ese nodo.
  % Respuesta del libro: i = 6 + 4e^(−5t) A.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  L = 2; i0 = 10;
  R_p = par([30 6]);
  V_Th = 12 * R_p;
  R_Th = R_p + 5;
  i_inf = V_Th / R_Th;
  tau = L / R_Th;
  printf('i(∞) = %.6g A\n', i_inf);
  printf('R_Th = %.6g Ω\n', R_Th);
  printf('τ = %.6g s\n', tau);
  printf('i(0.2 s) = %.6g A\n', i_inf + (i0 - i_inf) * exp(-0.2 / tau));
end
