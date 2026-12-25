function problema_de_practica_11_6()
  % Problema de práctica 11.6 (Alexander y Sadiku, 3.ª ed., sección 11.3, p. 467): carga resistiva de máxima potencia.
  % ZTh = (80 + j60) ∥ 90 ∥ (−j30); RL = |ZTh|; P = ½|VTh/(ZTh + RL)|²RL.
  % Respuesta del libro: RL = 30 Ω, P = 6.863 W.
  Vs = 120 * exp(1i * deg2rad(60));   % V, pico
  Zs = 80 + 60i; R = 90; ZC = -30i;   % Ω
  Zp = 1 / (1/R + 1/ZC);
  Zth = 1 / (1/Zs + 1/Zp);
  Vth = Vs * Zp / (Zs + Zp);
  RL = abs(Zth);
  P = @(r) abs(Vth / (Zth + r))^2 * r / 2;
  printf('Zth = %.6g%+.6gj Ω\n', partes(Zth));
  printf('Vth = %.6g%+.6gj V\n', partes(Vth));
  printf('RL = %.6g Ω\n', RL);
  printf('P = %.6g W\n', P(RL));
  printf('P con la expresión cerrada = %.6g W\n', abs(Vth)^2 / (4 * (abs(Zth) + real(Zth))));
  printf('P con 0.9 RL = %.6g W\n', P(0.9 * RL));
  printf('P con 1.1 RL = %.6g W\n', P(1.1 * RL));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
