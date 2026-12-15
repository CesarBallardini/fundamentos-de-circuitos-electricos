function problema_6_84()
  % Problema 6.84 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): potencia y energía de un inductor.
  % i = 5 sen^2(pi t) mA en 8 mH: v = L di/dt, p = v i y w = L i^2/2 en t = 0.5 s.
  L = 8e-3;                                  % H
  k = L * 5e-3 * pi * 5e-3 * 1e6 / pi;       % µW
  t = 0.5;                                   % s
  i = 5e-3 * sin(pi * t)^2;                  % A
  v = L * 5e-3 * pi * sin(2 * pi * t);       % V
  printf('p(t) = %s µW\n', sprintf('$%g\\pi\\sin(2\\pi t)\\sin^2(\\pi t)$', k));
  printf('p(0.5 s) = %.6g W\n', round(v * i * 1e15) / 1e15 + 0);
  printf('w(0.5 s) = %.6g nJ\n', 0.5 * L * i^2 * 1e9);
end
