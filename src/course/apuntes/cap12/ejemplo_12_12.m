function ejemplo_12_12()
  % Ejemplo 12.12 (Alexander y Sadiku, 3.ª ed., sección 12.9, pp. 530–534): Δ-Δ desbalanceado y corriente de la fuente.
  % Nodal con la estrella equivalente de la fuente (nodos 1-3: a, b, c; 4-6: A, B, C); Iab = (IbB - IaA)/3.
  % Respuesta del libro: Iab = 5.959∠−177.2° A (el libro imprime 5.595), IbB = 9.106∠168.5° A, IBC = 5.5∠172.5° A.
  vab = fasor(208, 10); vbc = fasor(208, -110); vca = fasor(208, 130);
  estrella = [vab - vca, vbc - vab, vca - vbc] / 3;   % Van, Vbn, Vcn equivalentes
  zl = 2 + 5j;
  zs = [1 4 zl; 2 5 zl; 3 6 zl; 4 5 50; 5 6 30j; 6 4 -40j];
  [v, il] = mna(zs, [1 0 estrella(1); 2 0 estrella(2); 3 0 estrella(3)], 6);
  imprimir_fasor('Iab', (il(2) - il(1)) / 3, 'A');
  imprimir_fasor('IbB', il(2), 'A');
  imprimir_fasor('IBC', (v(5) - v(6)) / 30j, 'A');
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end

function [v, i] = mna(zs, fuentes, n)
  % Análisis nodal modificado de una red de fasores. zs: filas [nodo nodo Z]; fuentes: filas [nodo+ nodo- V];
  % nodos 1..n, el 0 es la referencia. v: tensiones de nodo; i: corriente que cada fuente entrega por su borne +.
  m = size(fuentes, 1);
  A = zeros(n + m);
  b = zeros(n + m, 1);
  for k = 1:size(zs, 1)
    p = real(zs(k, 1)); q = real(zs(k, 2)); y = 1 / zs(k, 3);
    if p > 0, A(p, p) = A(p, p) + y; end
    if q > 0, A(q, q) = A(q, q) + y; end
    if p > 0 && q > 0, A(p, q) = A(p, q) - y; A(q, p) = A(q, p) - y; end
  end
  for k = 1:m
    p = real(fuentes(k, 1)); q = real(fuentes(k, 2));
    if p > 0, A(p, n + k) = 1; A(n + k, p) = 1; end
    if q > 0, A(q, n + k) = -1; A(n + k, q) = -1; end
    b(n + k) = fuentes(k, 3);
  end
  x = A \ b;
  v = x(1:n);
  i = -x(n + 1:end);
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
