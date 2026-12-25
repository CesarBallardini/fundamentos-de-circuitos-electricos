function problema_de_practica_11_12()
  % Problema de práctica 11.12 (Alexander y Sadiku, 3.ª ed., sección 11.6, p. 477): carga dada por su potencia reactiva.
  % Q = −10 kVAR (carga capacitiva); fp = cos(∠Z); |S| = |Q|/|sen ∠Z|; Vrms = √(|S||Z|), Vm = √2 Vrms.
  % Respuesta del libro: fp = 0.2588 adelantado, S = 10.35 kVA, Vm = 2.275 kV.
  Z = 250 * exp(1i * deg2rad(-75));   % Ω
  Q = -10e3;                          % VAR
  theta = angle(Z);
  Smod = Q / sin(theta);
  Vrms = sqrt(Smod * abs(Z));
  S = Vrms^2 / conj(Z);
  printf('fp = %.6g\n', cos(theta));
  printf('fp es = %s\n', 'adelantado');
  printf('|S| = %.6g kVA\n', Smod / 1e3);
  printf('P = %.6g kW\n', Smod * cos(theta) / 1e3);
  printf('V pico = %.6g kV\n', sqrt(2) * Vrms / 1e3);
  printf('S con la tensión = %.6g%+.6gj kVA\n', partes(S / 1e3));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
