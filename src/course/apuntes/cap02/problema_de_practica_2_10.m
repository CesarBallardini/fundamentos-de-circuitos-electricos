function problema_de_practica_2_10()
  % Problema de práctica 2.10 (Alexander y Sadiku, 3.ª ed., sección 2.6, p. 49): Rab de una red con diagonales.
  % Figura 2.39: ((20 || 5) + 1) || 20, más 2, en paralelo con 18 y 9, más 8.
  % Respuesta del libro: Rab = 11 Ω.
  paralelo = @(r) 1 / sum(1 ./ r);
  r_xz = paralelo([paralelo([20, 5]) + 1, 20]);
  r_xb = paralelo([18, 9, r_xz + 2]);
  printf('Rab = %.6g Ω\n', 8 + r_xb);
end
