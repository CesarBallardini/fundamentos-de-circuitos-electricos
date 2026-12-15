function problema_4_82()
  % Problema 4.82 (Alexander y Sadiku, 3.ª ed., sección 4.10): batería cargada con 2 Ω.
  % RTh = voc/isc; i = 12/(RTh + 2) y p = 2 i^2.
  rth = 12 / 20;          % voc/isc
  i = 12 / (rth + 2);
  printf('p = %.6g W\n', 2 * i^2);
end
