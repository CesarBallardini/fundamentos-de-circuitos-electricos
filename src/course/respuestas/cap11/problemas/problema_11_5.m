function problema_11_5()
  % Problema 11.5 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia promedio de cada elemento.
  % A ω = 2: j6 Ω y −j2 Ω; nodal en b; P = ½|I|²R.
  Vs = 8 * exp(-1i * deg2rad(40));   % V, pico
  omega = 2;                         % rad/s
  ZL = 1i * omega * 3; ZC = 1 / (1i * omega * 0.25);   % Ω
  Vb = Vs / (1 + 1 / ZL + 1 / (2 + ZC));   % nodal en b
  I1 = Vs - Vb;                      % por el resistor de 1 Ω
  I2 = Vb / (2 + ZC);                % por la rama de 2 Ω y el capacitor
  printf('P 1 Ω = %.6g W\n', 0.5 * abs(I1)^2 * 1);
  printf('P 3 H = %.6g W\n', 0.5 * abs(Vb / ZL)^2 * real(ZL));
  printf('P 2 Ω = %.6g W\n', 0.5 * abs(I2)^2 * 2);
  printf('P 0.25 F = %.6g W\n', 0.5 * abs(I2)^2 * real(ZC));
end
