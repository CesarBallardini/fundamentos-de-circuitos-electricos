function problema_de_practica_7_17()
  % Problema de práctica 7.17 (Alexander y Sadiku, 3.ª ed., sección 7.8, p. 290): respuesta escalón de un RC.
  % Figura 7.66: 12 V y 3 Ω por un interruptor al nodo de 6 Ω y 0.5 F (v), descargado.
  % Respuesta del libro: v = 8(1 − e^(−t)) V, t > 0.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  C = 0.5;
  V_Th = 12 * 6 / (3 + 6);
  R_Th = par([3 6]);
  tau = R_Th * C;
  printf('v(∞) = %.6g V\n', V_Th);
  printf('R_Th = %.6g Ω\n', R_Th);
  printf('τ = %.6g s\n', tau);
  printf('v(1 s) = %.6g V\n', V_Th * (1 - exp(-1 / tau)));
end
