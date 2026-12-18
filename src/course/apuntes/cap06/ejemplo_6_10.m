function ejemplo_6_10()
  % Ejemplo 6.10 (Alexander y Sadiku, 3.ª ed., sección 6.4, p. 230): energía almacenada en cd.
  % Figura 6.27 en cd: capacitor abierto, inductor en corto; un lazo de 1 + 5 Ohm con 12 V.
  % Respuesta del libro: i = iL = 2 A, vC = 10 V, wC = 50 J y wL = 4 J.
  i = 12 / (1 + 5);   % A
  vC = 5 * i;         % V
  printf('i = %.6g A\n', i);
  printf('vC = %.6g V\n', vC);
  printf('iL = %.6g A\n', i);
  printf('wC = %.6g J\n', 0.5 * 1 * vC^2);
  printf('wL = %.6g J\n', 0.5 * 2 * i^2);
end
