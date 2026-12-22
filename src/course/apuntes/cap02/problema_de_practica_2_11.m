function problema_de_practica_2_11()
  % Problema de práctica 2.11 (Alexander y Sadiku, 3.ª ed., sección 2.6, p. 50): conductancia equivalente.
  % Figura 2.41: (8 + 4) en serie con (2 + (6 serie 12)); en serie, G1 G2/(G1 + G2).
  % Respuesta del libro: Geq = 4 S.
  serie = @(g1, g2) g1 * g2 / (g1 + g2);
  g_arriba = 8 + 4;
  g_abajo = 2 + serie(6, 12);
  printf('Geq = %.6g S\n', serie(g_arriba, g_abajo));
end
