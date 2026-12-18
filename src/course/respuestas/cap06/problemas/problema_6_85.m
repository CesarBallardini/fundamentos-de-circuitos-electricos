function problema_6_85()
  % Problema 6.85 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): el elemento que integra una onda.
  % v = L di/dt: L = 5 V/(4 A/1 ms).
  L = 5 / (4 / 1e-3);   % H
  printf('componente = %s\n', 'reactor (inductor)');
  printf('L = %.6g mH\n', L * 1e3);
end
