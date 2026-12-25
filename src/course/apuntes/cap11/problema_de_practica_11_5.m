function problema_de_practica_11_5()
  % Problema de práctica 11.5 (Alexander y Sadiku, 3.ª ed., sección 11.3, p. 466): carga de máxima potencia.
  % Figura 11.10: ZTh = 5 ∥ (8 − j4 + j10); VTh de la fuente de 2 A; ZL = ZTh*, Pmáx = |VTh|²/(8RTh).
  % Respuesta del libro: ZL = 3.415 − j0.7317 Ω, Pmáx = 1.429 W.
  Is = 2;                                    % A, pico
  Za = 8; Zab = -4i; Zbc = 10i; Zc = 5;      % Ω
  Zth = 1 / (1/Zc + 1/(Zbc + Zab + Za));
  Zb = 1 / (1/(Zab + Za) + 1/(Zbc + Zc));
  Vth = Is * Zb * Zc / (Zbc + Zc);
  ZL = conj(Zth);
  Y = [1/Za + 1/Zab, -1/Zab, 0;
       -1/Zab, 1/Zab + 1/Zbc, -1/Zbc;
       0, -1/Zbc, 1/Zbc + 1/Zc + 1/ZL];
  V = Y \ [0; Is; 0];
  printf('Zth = %.6g%+.6gj Ω\n', partes(Zth));
  printf('Vth = %.6g%+.6gj V\n', partes(Vth));
  printf('ZL = %.6g%+.6gj Ω\n', partes(ZL));
  printf('Pmáx = %.6g W\n', abs(Vth)^2 / (8 * real(Zth)));
  printf('P en ZL = %.6g W\n', abs(V(3) / ZL)^2 * real(ZL) / 2);
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
