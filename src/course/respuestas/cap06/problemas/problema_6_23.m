function problema_6_23()
  % Problema 6.23 (Alexander y Sadiku, 3.ª ed., sección 6.3): tensiones y energías de una red de capacitores.
  % Figura 6.57: 120 V sobre 4 µF en serie con 2 µF || (6 µF serie 3 µF); carga común en serie.
  serie = @(c) 1 / sum(1 ./ c);   % capacitores en serie: serie([C1 C2 ...])
  rama = serie([6e-6 3e-6]);                 % F
  q = serie([4e-6, 2e-6 + rama]) * 120;      % C, carga total
  v4 = q / 4e-6;
  vx = 120 - v4;
  q63 = rama * vx;
  v = [v4 vx q63 / 6e-6 q63 / 3e-6];         % V: 4, 2, 6 y 3 µF
  C = [4e-6 2e-6 6e-6 3e-6];
  w = 0.5 * C .* v.^2 * 1e3;                 % mJ
  printf('a) v 4 µF = %.6g V\n', v(1));
  printf('a) v 2 µF = %.6g V\n', v(2));
  printf('a) v 6 µF = %.6g V\n', v(3));
  printf('a) v 3 µF = %.6g V\n', v(4));
  printf('b) w 4 µF = %.6g mJ\n', w(1));
  printf('b) w 2 µF = %.6g mJ\n', w(2));
  printf('b) w 6 µF = %.6g mJ\n', w(3));
  printf('b) w 3 µF = %.6g mJ\n', w(4));
end
