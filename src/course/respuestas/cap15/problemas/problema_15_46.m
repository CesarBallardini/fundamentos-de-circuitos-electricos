function problema_15_46()
  % Problema 15.46 (Alexander y Sadiku, 3.ª ed., sección 15.5): convoluciones con impulso, escalón y exponencial.
  % Selección del impulso en a) y b); integral numérica en c) y d); comprobación con los productos en s.
  escalon_y = @(t) 4 * (t >= 0);
  exponencial_z = @(t) exp(-2 * t) .* (t >= 0);
  printf('a) x ∗ y = %s\n', '$8$');
  printf('a) en t = 1 s = %s\n', numeros(2 * escalon_y(1)));
  printf('b) x ∗ z = %s\n', '$2e^{-2t}$');
  printf('b) en t = 1 s = %s\n', numeros(2 * exponencial_z(1)));
  printf('c) y ∗ z = %s\n', '$2 - 2e^{-2t}$');
  printf('c) en t = 1 s = %s\n', numeros(convolucion(escalon_y, exponencial_z, 1, [], [], 0, 0)));
  printf('d) y ∗ (y + z) = %s\n', '$2 + 16t - 2e^{-2t}$');
  printf('d) en t = 1 s = %s\n', numeros(convolucion(escalon_y, @(t) escalon_y(t) + exponencial_z(t), 1, [], [], 0, 0)));
  % Cada fila: inciso y el producto de transformadas (numerador, denominador).
  productos = {'a', [8], [1 0]; 'b', [2], [1 2]; 'c', [4], [1 2 0]; 'd', [20 32], [1 2 0 0]};
  for k = 1:size(productos, 1)
    [r, p, e] = fracciones(productos{k, 2}, productos{k, 3});
    printf('%s) en t = 1 s por la transformada = %s\n', productos{k, 1}, numeros(inversa(r, p, e, 1)));
  end
end

function y = convolucion(x, h, t, cortes_x, cortes_h, inicio_x, inicio_h)
  % (x * h)(t) = integral de x(l) h(t - l) dl, con l desde el comienzo de x hasta t menos el comienzo de h,
  % por tramos entre los saltos de x (cortes_x) y los de h(t - l) (t menos cada uno de cortes_h).
  a = inicio_x;
  b = t - inicio_h;
  y = 0;
  if b <= a, return; end
  c = [cortes_x, t - cortes_h];
  puntos = unique([a, c(c > a & c < b), b]);
  for k = 1:numel(puntos) - 1
    y = y + integral(@(l) x(l) .* h(t - l), puntos(k), puntos(k + 1), 'AbsTol', 1e-12, 'RelTol', 1e-10);
  end
end

function [r, p, e, k] = fracciones(num, den)
  % Residuos r, polos p, potencia e de cada término r/(s - p)^e y parte entera k de num/den (residue),
  % ordenados por polo (parte real y después imaginaria, de menor a mayor) y potencia, como en Python.
  [r, p, k, e] = residue(num, den);
  [~, orden] = sortrows([round(real(p) * 1e9), round(imag(p) * 1e9), e]);
  r = r(orden);
  p = p(orden);
  e = e(orden);
end

function f = inversa(r, p, e, t)
  % Parte regular de la inversa en t >= 0: suma de r t^(e-1)/(e-1)! e^(pt), las fracciones término a término.
  terminos = r .* t .^ (e - 1) ./ factorial(e - 1) .* exp(p * t);
  f = real(sum(terminos));
  if abs(f) < 1e-9 * sum(abs(terminos))   % residuo de redondeo de una suma que se anula: va a cero
    f = 0;
  end
end

function texto = numeros(valores)
  % Texto de uno o varios números: 6 cifras, complejos como a+bj y las partes de redondeo en cero.
  cero = 1e-9 * max(abs(valores(:)));   % menor que esto, relativo al mayor, es redondeo
  partes = cell(1, numel(valores));
  for k = 1:numel(valores)
    re = real(valores(k));
    im = imag(valores(k));
    if abs(re) <= cero, re = 0; end
    if abs(im) <= cero, im = 0; end
    partes{k} = sprintf('%.6g', re + 0);
    if im ~= 0, partes{k} = [partes{k} sprintf('%+.6gj', im)]; end
  end
  texto = strjoin(partes, ', ');
end
