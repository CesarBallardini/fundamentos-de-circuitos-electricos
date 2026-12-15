function problema_6_34()
  % Problema 6.34 (Alexander y Sadiku, 3.ª ed., sección 6.4): tensión y potencia de un inductor en t = 3 s.
  % i = 6 exp(-t/2) A en 10 mH: v = L di/dt y p = v i en t = 3 s.
  L = 10e-3; t = 3;          % H, s
  i = 6 * exp(-t / 2);       % A
  v = L * (-0.5) * i;        % V, L di/dt
  printf('v(3 s) = %.6g mV\n', v * 1e3);
  printf('p(3 s) = %.6g mW\n', v * i * 1e3);
end
