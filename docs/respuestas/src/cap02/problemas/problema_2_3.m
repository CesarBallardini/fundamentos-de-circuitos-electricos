function problema_2_3()
  % Problema 2.3 (Alexander y Sadiku, 3.ª ed., sección 2.2): radio de una barra de silicio.
  % R = rho L / (pi r^2), despejando r.
  rho = 6.4e2;   % resistividad del silicio, ohm·m (tabla 2.1)
  L = 0.04;      % m
  R = 240;       % Ω
  r = sqrt(rho * L / (pi * R));   % m
  printf('r = %.6g cm\n', r * 100);
end
