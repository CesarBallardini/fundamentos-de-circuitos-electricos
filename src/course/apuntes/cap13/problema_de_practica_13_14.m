function problema_de_practica_13_14()
  % Problema de práctica 13.14 (Alexander y Sadiku, 3.ª ed., sección 13.8, p. 591): un ideal 2:3 entre dos ramas.
  % Nodos P y C, V2 = -(3/2) V1, la corriente que sale por S es -(2/3) I1.
  % Respuesta del libro: V1 = 63.1/28.65° V, V2 = 94.64/-151.4° V.
  Vs = 100 * exp(1i * deg2rad(20)); n = 1.5;
  Zs = 20 + 15j; Zc = -16j;
  A = [1/10,  0,                        1;     % nodo P
       -n/30, -1/30,                    1/n;   % borne S
       n/30,  1/Zs + 1/30 + 1/Zc,       0];    % nodo C
  x = A \ [Vs / 10; 0; Vs / Zs];
  V1 = x(1); VC = x(2); I1 = x(3);
  V2 = -n * V1;
  IS = -I1 / n;
  S = Vs * conj((Vs - V1) / 10 + (Vs - VC) / Zs);
  Sabs = 10 * abs((Vs - V1) / 10)^2 + Zs * abs((Vs - VC) / Zs)^2 + 30 * abs(IS)^2 + Zc * abs(VC / Zc)^2;
  printf('V1 = %.6g%+.6gj V\n', partes(V1));
  printf('V2 = %.6g%+.6gj V\n', partes(V2));
  printf('VC = %.6g%+.6gj V\n', partes(VC));
  printf('S fuente = %.6g%+.6gj VA\n', partes(S));
  printf('S absorbida por los elementos = %.6g%+.6gj VA\n', partes(Sabs));
  printf('S primario = %.6g%+.6gj VA\n', partes(V1 * conj(I1)));
  printf('S secundario, entregada = %.6g%+.6gj VA\n', partes(V2 * conj(IS)));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end
