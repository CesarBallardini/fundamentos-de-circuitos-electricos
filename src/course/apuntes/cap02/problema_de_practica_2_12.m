function problema_de_practica_2_12()
  % Problema de práctica 2.12 (Alexander y Sadiku, 3.ª ed., sección 2.6, p. 51): reducir y volver.
  % Figura 2.43: 12 || 6 en serie con 10 || 40; divisor de tensión y ley de Ohm.
  % Respuesta del libro: v1 = 5 V, i1 = 416.7 mA, p1 = 2.083 W, v2 = 10 V, i2 = 250 mA, p2 = 2.5 W.
  paralelo = @(r) 1 / sum(1 ./ r);
  r_arriba = paralelo([12, 6]);
  r_abajo = paralelo([10, 40]);
  v2 = 15 * r_abajo / (r_arriba + r_abajo);
  v1 = 15 - v2;
  printf('v1 = %.6g V\n', v1);
  printf('i1 = %.6g mA\n', v1 / 12 * 1e3);
  printf('p1 = %.6g W\n', v1^2 / 12);
  printf('v2 = %.6g V\n', v2);
  printf('i2 = %.6g mA\n', v2 / 40 * 1e3);
  printf('p2 = %.6g W\n', v2^2 / 40);
end
