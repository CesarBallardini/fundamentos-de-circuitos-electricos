function problema_de_practica_10_10()
  % Problema de práctica 10.10 (Alexander y Sadiku, 3.ª ed., sección 10.6, p. 430): equivalente de Norton.
  % Figura 10.30: ZN = (4 + j2) ∥ (9 − j3); IN con a y b en corto; Io por divisor de corriente.
  % Respuesta del libro: ZN = 3.176 + j0.706 Ω, IN = 8.396∠−32.68° A, Io = 1.971∠−2.101° A.
  Za = 4 + 2i; Zm = 1 - 3i; Zc = 10 - 5i;
  Is = -4i;
  ZN = 1 / (1 / Za + 1 / (8 + Zm));
  VM = (Is + 20 / 8) / (1 / 8 + 1 / Zm);
  IN = 20 / Za + VM / Zm;
  Io = IN * ZN / (ZN + Zc);
  A = [1/8 + 1/Zm,  -1/Zm;
       -1/Zm,       1/Zm + 1/Za + 1/Zc];
  x = A \ [Is + 20/8; 20/Za];   % comprobación con el circuito completo
  printf('ZN = %.6g%+.6gj Ω\n', partes(ZN));
  printf('IN = %.6g%+.6gj A\n', partes(IN));
  printf('Io = %.6g%+.6gj A\n', partes(Io));
  printf('Io con el circuito completo = %.6g%+.6gj A\n', partes(x(2) / Zc));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
