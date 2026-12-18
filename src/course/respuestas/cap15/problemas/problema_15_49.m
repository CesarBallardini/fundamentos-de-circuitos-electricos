function problema_15_49()
  % Problema 15.49 (Alexander y Sadiku, 3.ª ed., sección 15.5): rampa con exponencial y coseno con coseno.
  % a) fórmula (texto), comprobada con a = -0.7; b) la integral numérica en t = 1 s y la inversa de s^2/(s^2 + 1)^2.
  a = -0.7;   % valor de muestra para la comprobación de a)
  rampa = @(t) t .* (t >= 0);
  exponencial = @(t) exp(a * t) .* (t >= 0);
  coseno = @(t) cos(t) .* (t >= 0);
  printf('a) t ∗ e^(at)u(t) = %s\n', '$\frac{e^{at} - 1 - at}{a^{2}}$');
  printf('b) cos t ∗ cos t = %s\n', '$0.5\sin(t) + 0.5t\cos(t)$');
  printf('b) en t = 1 s = %s\n', numeros(convolucion(coseno, coseno, 1, [], [], 0, 0)));
  printf('a) con a = −0.7, en t = 1 s, por la integral = %s\n', numeros(convolucion(rampa, exponencial, 1, [], [], 0, 0)));
  printf('a) con a = −0.7, en t = 1 s, por la fórmula = %s\n', numeros((exp(a) - 1 - a) / a^2));
  [r, p, e] = fracciones([1 0 0], conv([1 0 1], [1 0 1]));
  printf('b) en t = 1 s por la transformada = %s\n', numeros(inversa(r, p, e, 1)));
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
