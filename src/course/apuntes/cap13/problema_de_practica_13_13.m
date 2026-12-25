function problema_de_practica_13_13()
  % Problema de práctica 13.13 (Alexander y Sadiku, 3.ª ed., sección 13.8, p. 589): io con dos bobinas acopladas.
  % Tres mallas horarias, w = 4 rad/s; IA e IB entran por los puntos: +jwM; io = IC.
  % Respuesta del libro: io = 0.1006 cos(4t + 68.52°) A.
  w = 4; Vs = 8 * exp(1i * deg2rad(50));
  M = 0.4 * sqrt(5 * 4);
  ZM = 1i * w * M;
  ZC = 1 / (1i * w * 25e-3);
  Z = [20 + 1i*w*5 + 10, ZM,                          -10;
       ZM,               1i*w*4 + 12 + 1i*w*6 + ZC,   -ZC;
       -10,              -ZC,                         10 + ZC + 8];
  I = Z \ [Vs; 0; 0];
  PR = (20 * abs(I(1))^2 + 10 * abs(I(1) - I(3))^2 + 12 * abs(I(2))^2 + 8 * abs(I(3))^2) / 2;
  printf('M = %.6g H\n', M);
  printf('IA = %.6g%+.6gj A\n', partes(I(1)));
  printf('IB = %.6g%+.6gj A\n', partes(I(2)));
  printf('Io = %.6g%+.6gj A\n', partes(I(3)));
  printf('|io| = %.6g A\n', abs(I(3)));
  printf('∠io = %.6g °\n', rad2deg(angle(I(3))));
  printf('P fuente = %.6g W\n', real(Vs * conj(I(1))) / 2);
  printf('P resistores = %.6g W\n', PR);
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
