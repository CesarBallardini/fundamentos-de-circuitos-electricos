function problema_10_63()
  % Problema 10.63 (Alexander y Sadiku, 3.ª ed., sección 10.6): equivalente de Norton.
  % ZN con la fuente abierta; IN por división de corriente.
  pol = @(m, a) m * exp(1i * a * pi / 180);   % fasor m∠a° (a en grados)
  par = @(a, b) a * b / (a + b);           % dos impedancias en paralelo
  w = 200;                                    % rad/s
  Is = pol(4, 30);
  Zp = par(1i*w*10, 2e3);                     % j2000 || 2000 Ω
  ZC = 1/(1i*w*5e-6);                         % -j1000 Ω
  ZN = Zp + ZC;
  IN = Is * Zp / (Zp + ZC);
  printf('ZN = %.6g%+.6gi Ω\n', partes(ZN));
  printf('IN = %.6g%+.6gi A\n', partes(IN));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
