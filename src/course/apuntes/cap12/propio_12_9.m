function propio_12_9()
  % Ejemplo propio 12.9: los dos wattímetros en la planta y en la carga de cuatro hilos (datos supuestos).
  % W1 en la línea a, W2 en la c, línea común b, secuencia abc; P1 = VL·IL·cos(θ + 30°), P2 = VL·IL·cos(θ − 30°).
  % Resultado de los apuntes: 36.81 y 113.19 kW; 60.77 y 89.23 kW; −5.02 y 17.02 kW; 6600 y 5674.7 W.
  [p1, p2, qt] = lecturas(150e3, 0.75);
  [p1b, p2b, qtb] = lecturas(150e3, 0.95);
  [p1m, p2m, qtm] = lecturas(12e3, 0.3);
  v = fasor(220, [0, -120, 120]);
  z = [220^2 / 4400, 220^2 / 2200, fasor(220^2 / 3300, acosd(0.8))];
  i = v ./ z;
  y = 1 ./ z;
  ic = (v - sum(v .* y) / sum(y)) .* y;
  v_ab = v(1) - v(2); v_cb = v(3) - v(2);
  printf('P1 sin el banco = %.6g kW\n', p1 / 1e3);
  printf('P2 sin el banco = %.6g kW\n', p2 / 1e3);
  printf('QT sin el banco = %.6g kvar\n', qt / 1e3);
  printf('P1 con el banco = %.6g kW\n', p1b / 1e3);
  printf('P2 con el banco = %.6g kW\n', p2b / 1e3);
  printf('QT con el banco = %.6g kvar\n', qtb / 1e3);
  printf('P1 del motor = %.6g kW\n', p1m / 1e3);
  printf('P2 del motor = %.6g kW\n', p2m / 1e3);
  printf('QT del motor = %.6g kvar\n', qtm / 1e3);
  printf('P1 con neutro = %.6g W\n', real(v_ab * conj(i(1))));
  printf('P2 con neutro = %.6g W\n', real(v_cb * conj(i(3))));
  printf('error de la suma de las dos lecturas = %.6g W\n', -real(v(2) * conj(sum(i))));
  printf('Pa con tres wattímetros = %.6g W\n', real(v(1) * conj(i(1))));
  printf('Pb con tres wattímetros = %.6g W\n', real(v(2) * conj(i(2))));
  printf('Pc con tres wattímetros = %.6g W\n', real(v(3) * conj(i(3))));
  printf('P1 con el neutro cortado = %.6g W\n', real(v_ab * conj(ic(1))));
  printf('P2 con el neutro cortado = %.6g W\n', real(v_cb * conj(ic(3))));
end

function [p1, p2, qt] = lecturas(p, fp)
  % P1, P2 y QT de una carga balanceada de potencia p y factor de potencia fp inductivo.
  theta = acos(fp);
  vl_il = p / fp / sqrt(3);
  p1 = vl_il * cos(theta + pi / 6);
  p2 = vl_il * cos(theta - pi / 6);
  qt = sqrt(3) * (p2 - p1);
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end

function imprimir_fasor(nombre, z, unidad)
  % Imprime «nombre = a+bj unidad» y debajo el módulo y el ángulo; una parte menor que 1e-9 del módulo es 0.
  x = [real(z), imag(z)];
  x(abs(x) <= 1e-9 * abs(z)) = 0;
  u = '';
  if ~isempty(unidad), u = [' ' unidad]; end
  ancho = sum(double(nombre) < 128 | double(nombre) >= 192);   % caracteres, no bytes (UTF-8)
  printf('%s = %.6g%+.6gj%s\n', nombre, x(1), x(2), u);
  printf('%s = %.6g%s ∠ %.6g°\n', blanks(ancho), abs(z), u, atan2(x(2), x(1)) * 180 / pi);
end
