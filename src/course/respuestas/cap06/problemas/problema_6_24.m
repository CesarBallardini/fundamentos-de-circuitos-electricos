function problema_6_24()
  % Problema 6.24 (Alexander y Sadiku, 3.ª ed., sección 6.3): tensiones y energías de otra red de capacitores.
  % Figura 6.58: 90 V sobre 30 µF y sobre 60 µF en serie con 14 µF || (20 µF serie 80 µF).
  serie = @(c) 1 / sum(1 ./ c);   % capacitores en serie: serie([C1 C2 ...])
  z = serie([20e-6 80e-6]);              % F
  y = 14e-6 + z;
  q60 = serie([60e-6 y]) * 90;           % C
  vy = 90 - q60 / 60e-6;
  q20 = z * vy;
  v = [90, q60 / 60e-6, vy, q20 / 20e-6, q20 / 80e-6];   % V: 30, 60, 14, 20 y 80 µF
  C = [30e-6 60e-6 14e-6 20e-6 80e-6];
  w = 0.5 * C .* v.^2 * 1e3;             % mJ
  printf('a) v 30 µF = %.6g V\n', v(1));
  printf('a) v 60 µF = %.6g V\n', v(2));
  printf('a) v 14 µF = %.6g V\n', v(3));
  printf('a) v 20 µF = %.6g V\n', v(4));
  printf('a) v 80 µF = %.6g V\n', v(5));
  printf('b) w 30 µF = %.6g mJ\n', w(1));
  printf('b) w 60 µF = %.6g mJ\n', w(2));
  printf('b) w 14 µF = %.6g mJ\n', w(3));
  printf('b) w 20 µF = %.6g mJ\n', w(4));
  printf('b) w 80 µF = %.6g mJ\n', w(5));
end
