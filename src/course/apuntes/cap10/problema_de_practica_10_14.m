function problema_de_practica_10_14()
  % Problema de práctica 10.14 (Alexander y Sadiku, 3.ª ed., sección 10.8, p. 437): dos fuentes de tensión flotantes.
  % Figura 10.40: supernodo N-T (VT = VN − 12), VR = 4Ix; incógnitas VN y Vx; balance de potencia como comprobación.
  % Respuesta del libro: Vx = 9.842∠44.78° V, Ix = 2.584∠158° A.
  Is = 4 * exp(1i * 60 * pi / 180);
  Zs = 1 + 2i;
  yt = 1 / (-0.25i);
  k = 4 / Zs;
  A = [1/2 + 1/Zs + yt * (1 - k),  -1/Zs + yt * k;
       -1/Zs - k/Zs,               1/Zs + 1/(-1i) + (1 + k)/Zs];
  x = A \ [Is + 12 * yt; 0];
  VN = x(1); Vx = x(2);
  Ix = (VN - Vx) / Zs;
  VT = VN - 12; VR = 4 * Ix;
  I12 = (VT - VR) * yt;
  Iout = (Vx - VR) / Zs + I12;
  S = [abs(VN)^2 / 2, Zs * abs(Ix)^2, -1i * abs(Vx)^2, Zs * abs((Vx - VR) / Zs)^2, -0.25i * abs(I12)^2, ...
       -VN * conj(Is), (VN - VT) * conj(I12), VR * conj(Iout)] / 2;
  printf('Vx = %.6g%+.6gj V\n', partes(Vx));
  printf('Ix = %.6g%+.6gj A\n', partes(Ix));
  printf('suma de potencias complejas absorbidas = %.6g%+.6gj VA\n', partes(sum(S)));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
