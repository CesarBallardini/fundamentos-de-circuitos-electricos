function problema_de_practica_2_9()
  % Problema de práctica 2.9 (Alexander y Sadiku, 3.ª ed., sección 2.6, p. 48): resistencia equivalente por reducción.
  % Figura 2.36: (4 + 5 + 3) || 4, más 3, en paralelo con 6, más 2 y 1.
  % Respuesta del libro: Req = 6 Ω.
  paralelo = @(r) 1 / sum(1 ./ r);
  r_fondo = paralelo([4 + 5 + 3, 4]);
  r_medio = paralelo([3 + r_fondo, 6]);
  printf('Req = %.6g Ω\n', 2 + r_medio + 1);
end
