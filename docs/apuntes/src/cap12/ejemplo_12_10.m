function ejemplo_12_10()
  % Ejemplo 12.10 (Alexander y Sadiku, 3.ª ed., sección 12.8, pp. 527–528): estrella desbalanceada de tres conductores.
  % Millman: VNn = sum(V./Z)/sum(1./Z); Ia = (Van - VNn)/ZA...; S carga = sum |I|^2 Z; S fuente = -sum V conj(I).
  % Respuesta del libro: Ia = 56.78∠0°, Ib = 25.46∠135°, Ic = 42.75∠−155.1° A; SL = 6480 − j2156 VA; Ss = −6480 + j2156 VA.
  v = fasor(120, [0 -120 120]);
  z = [5j, 10, -10j];
  il = (v - millman(v, z)) ./ z;              % Ia, Ib, Ic
  imprimir_fasor('Ia', il(1), 'A');
  imprimir_fasor('Ib', il(2), 'A');
  imprimir_fasor('Ic', il(3), 'A');
  imprimir_fasor('S carga', sum(abs(il).^2 .* z), 'VA');
  imprimir_fasor('S fuente', -sum(v .* conj(il)), 'VA');
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end

function vnn = millman(v, z)
  % Tensión VNn del neutro de una estrella sin neutro: sum(V./Z)/sum(1./Z), con V las fuentes respecto de n.
  vnn = sum(v ./ z) / sum(1 ./ z);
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
