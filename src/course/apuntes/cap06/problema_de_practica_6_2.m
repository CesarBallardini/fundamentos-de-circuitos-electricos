function problema_de_practica_6_2()
  % Problema de práctica 6.2 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 220): corriente con tensión senoidal.
  % v = 50 sen 2000t V sobre 10 µF: i = C dv/dt = C w Vm cos 2000t.
  % Respuesta del libro: cos 2000t A.
  C = 10e-6;                % F
  Vm = 50; omega = 2000;    % V, rad/s
  Im = C * omega * Vm;      % amplitud de i = C dv/dt
  printf('i(t) = %s A\n', sprintf('$%g\\cos 2000t$', Im));
  printf('i máx = %.6g A\n', Im);
end
