function problema_6_37()
  % Problema 6.37 (Alexander y Sadiku, 3.ª ed., sección 6.4): tensión y energía de un inductor con corriente senoidal.
  % i = 4 sen 100t A en 12 mH: v = L di/dt = 4.8 cos 100t V; w = L i^2/2 en t = pi/200 s.
  L = 12e-3;                       % H
  Vm = L * 4 * 100;                % V, amplitud de v
  i = 4 * sin(100 * pi / 200);     % A en t = pi/200 s
  printf('v(t) = %s V\n', sprintf('$%g\\cos 100t$', Vm));
  printf('w(π/200 s) = %.6g J\n', 0.5 * L * i^2);
end
