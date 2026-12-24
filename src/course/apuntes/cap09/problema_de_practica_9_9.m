function problema_de_practica_9_9()
  % Problema de práctica 9.9 (Alexander y Sadiku, 3.ª ed., sección 9.5, p. 389): un circuito RL serie.
  % Figura 9.17: vs = 5 sen 10t V en serie con 4 Ω y 0.2 H; v es la tensión del inductor. En coseno,
  % Vs = 5∠−90° V; a ω = 10 rad/s el inductor es j2 Ω: I = Vs/(4 + j2) y V = j2 I. Las fases en seno son las de
  % coseno más 90°.
  %
  % Respuesta del libro: v = 2.236 sen(10t + 63.43°) V, i = 1.118 sen(10t − 26.57°) A.
  fasor = @(m, grados) m * exp(1j * grados * pi / 180);   % módulo y ángulo en grados
  omega = 10;
  ZL = 1j * omega * 0.2;        % j2 Ω
  Vs = fasor(5, -90);           % 5 sen 10t = 5 cos(10t - 90°)
  I = Vs / (4 + ZL);
  V = ZL * I;
  imprimir_fasor('I', I, ' A');
  imprimir_fasor('V', V, ' V');
  printf('φi en seno = %.6g °\n', angle(I) * 180 / pi + 90);
  printf('φv en seno = %.6g °\n', angle(V) * 180 / pi + 90);
end

function imprimir_fasor(nombre, z, unidad)
  % Imprime «nombre = a+bj unidad» y debajo la forma polar «nombre = módulo∠ángulo° unidad».
  % Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0.
  a = real(z);
  b = imag(z);
  if abs(a) < 1e-9 * abs(z), a = 0; end
  if abs(b) < 1e-9 * abs(z), b = 0; end
  printf('%s = %.6g%+.6gj%s\n', nombre, a, b, unidad);
  printf('%s = %.6g∠%.6g°%s\n', nombre, abs(complex(a, b)), angle(complex(a, b)) * 180 / pi, unidad);
end
