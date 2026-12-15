function problema_1_21()
  % Problema 1.21 (Alexander y Sadiku, 3.ª ed., sección 1.7): carga y electrones que pasan en un día por una lámpara.
  % I = P/V; q = I t en un día; n = q/e.
  e = 1.602176634e-19;   % carga elemental, C
  I = 60 / 120;          % A, I = P/V
  q = I * 24 * 3600;     % C, un día
  printf('I = %.6g A\n', I);
  printf('q = %.6g C\n', q);
  printf('electrones = %.6g\n', q / e);
end
