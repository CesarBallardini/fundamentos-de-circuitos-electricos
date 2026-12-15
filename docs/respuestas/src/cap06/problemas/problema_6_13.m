function problema_6_13()
  % Problema 6.13 (Alexander y Sadiku, 3.ª ed., sección 6.2): tensiones de dos capacitores en cd.
  % Figura 6.49 en cd: capacitores abiertos, una malla de 60 Ohm con 60 V.
  i = 60 / (20 + 10 + 30);   % A
  printf('v1 = %.6g V\n', 30 * i);
  printf('v2 = %.6g V\n', 60 - 20 * i);
end
