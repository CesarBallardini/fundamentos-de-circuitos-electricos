function problema_2_77()
  % Problema 2.77 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): resistencias con resistores normalizados.
  % Combinaciones serie-paralelo con el menor número de resistores; se comprueba el valor de cada una.
  % Cada combinación da su meta; la búsqueda del mínimo de resistores está en la versión de Python.
  par = @(r) 1 / sum(1 ./ r);
  valores = [par([20 20 20 20]), 300 + 1.8 + par([20 20]), 24e3 + par([24e3, 24e3 + 24e3]), ...
             par([56e3 56e3]) + 24e3 + 300 + 20];
  metas = [5 311.8 40e3 52.32e3];
  if any(abs(valores - metas) > 1e-9 * metas)
    error('una combinación no da su meta');
  end
  printf('a) 5 Ω = %s\n', '20 ∥ 20 ∥ 20 ∥ 20 (4 resistores)');
  printf('b) 311.8 Ω = %s\n', '300 + 1.8 + 20 ∥ 20 (4 resistores)');
  printf('c) 40 kΩ = %s\n', '24k + 24k ∥ (24k + 24k) (4 resistores)');
  printf('d) 52.32 kΩ = %s\n', '56k ∥ 56k + 24k + 300 + 20 (5 resistores)');
end
