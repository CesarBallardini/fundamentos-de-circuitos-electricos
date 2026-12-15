function problema_1_11()
  % Problema 1.11 (Alexander y Sadiku, 3.ª ed., secciones 1.4 y 1.5): carga y energía de una batería.
  % q = I t; W = V q con tensión y corriente constantes.
  V = 1.2;          % V
  I = 85e-3;        % A
  t = 12 * 3600;    % s
  q = I * t;        % C
  printf('q = %.6g C\n', q);
  printf('W = %.6g J\n', V * q);
end
