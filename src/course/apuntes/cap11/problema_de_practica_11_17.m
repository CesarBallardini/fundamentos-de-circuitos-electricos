function problema_de_practica_11_17()
  % Problema de práctica 11.17 (Alexander y Sadiku, 3.ª ed., sección 11.9, p. 487): la factura de una fábrica de papel.
  % Costo = 5.00 D + 0.08 · 50 000 + 0.05 (W − 50 000), con D en kW y W en kWh.
  % Respuesta del libro: USD 186 500.
  D = 32000; W = 500000;    % kW, kWh
  demanda = 5.00 * D;
  energia = 0.08 * 50000 + 0.05 * (W - 50000);
  printf('cargo por demanda = %.6g USD\n', demanda);
  printf('cargo por energía = %.6g USD\n', energia);
  printf('costo = %.6g USD\n', demanda + energia);
  printf('energía por el otro camino = %.6g USD\n', 0.05 * W + (0.08 - 0.05) * 50000);
end
