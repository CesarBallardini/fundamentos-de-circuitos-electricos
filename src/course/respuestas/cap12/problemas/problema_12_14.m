function problema_12_14()
  % Problema 12.14 (Alexander y Sadiku, 3.ª ed., sección 12.4): líneas de 1 + j2 Ω y delta de 12 + j2 Ω.
  % Previsto: Ia = Van/(Zl + ZΔ/3). Literal: nodal (1 = a, 2 = c, 3 = A, 4 = B, 5 = C) con la fuente b invertida en C.
  zl = 1 + 2j; zc = 12 + 2j;
  il = 100 / (zl + zc / 3) * fasor(1, [0 -120 120]);
  zs = [1 3 zl; 2 5 zl; 3 4 zc; 4 5 zc; 3 5 zc; 5 4 zl];
  [~, lit] = mna(zs, [1 0 fasor(100, 0); 2 0 fasor(100, 120); 5 0 fasor(100, 60)], 5);
  imprimir_fasor('Ia', il(1), 'A');
  imprimir_fasor('Ib', il(2), 'A');
  imprimir_fasor('Ic', il(3), 'A');
  imprimir_fasor('literal: Ia', lit(1), 'A');
  imprimir_fasor('literal: Ib', lit(3), 'A');
  imprimir_fasor('literal: Ic', lit(2), 'A');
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
