function problema_4_86()
  % Problema 4.86 (Alexander y Sadiku, 3.ª ed., sección 4.10): caja negra medida con carga variable.
  % V = VTh - RTh i con las filas de 8 y 14 ohm; luego i = VTh/(RTh + 4) y p = VTh^2/(4 RTh).
  A = [1, -1;      % VTh - RTh i = V, con 8 ohm (1 A, 8 V)
       1, -0.75];  % y con 14 ohm (0.75 A, 10.5 V)
  x = A \ [8; 10.5];
  vth = x(1); rth = x(2);
  printf('VTh = %.6g V\n', vth);
  printf('RTh = %.6g Ω\n', rth);
  printf('a) i con 4 Ω = %.6g A\n', vth / (rth + 4));
  printf('b) p máx = %.6g W\n', vth^2 / (4 * rth));
end
