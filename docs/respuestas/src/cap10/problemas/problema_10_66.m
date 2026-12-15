function problema_10_66()
  % Problema 10.66 (Alexander y Sadiku, 3.ª ed., sección 10.6): Thevenin y Norton con una fuente controlada.
  % Incógnitas [VA; Va], con VX = Va - 12; Zth con 1 A de prueba.
  ZC = 1/(1i*10*10e-3);                       % -j10 Ω
  ZL = 1i*10*0.5;                             % j5 Ω
  A = [1/10 + 1/ZC,  -1/ZC;                   % nodo A
       1/ZC + 2,     -1/ZC - 1/ZL];           % nodo a (entra 2 VA)
  x = A \ [-2i - 12/ZC; -12/ZC];
  Vth = x(2);
  x = A \ [0; -1];                            % fuentes anuladas y 1 A en a
  Zth = x(2);
  printf('Zth = %.6g%+.6gi Ω\n', partes(Zth));
  printf('Vth = %.6g%+.6gi V\n', partes(Vth));
  printf('IN = %.6g%+.6gi A\n', partes(Vth / Zth));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
