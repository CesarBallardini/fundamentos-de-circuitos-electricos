function problema_15_54()
  % Problema 15.54 (Alexander y Sadiku, 3.ª ed., sección 15.6): ecuación subamortiguada con excitación exponencial.
  % Transformada de la ecuación, despeje, fracciones parciales e inversa; comprobación de las condiciones iniciales.
  i0 = 0;    % i(0)
  di0 = 2;   % i'(0)
  num = [0 0 2] + conv([i0, di0 + 4 * i0], [1 2]);   % 2 + (s i(0) + i'(0) + 4 i(0))(s + 2)
  den = conv([1 4 5], [1 2]);
  % i(t): un término (numerador, denominador, retardo) por fila.
  f_ = {num, den, 0};
  printf('i(t) = %s\n', '$2e^{-2t} - e^{-2t}(2\cos(t) - 2\sin(t))$');
  printf('i(1) = %s\n', numeros(valor(f_, 1.0)));
  incisos = {'', f_};
  for i = 1:size(incisos, 1)
    [inciso, terminos] = incisos{i, :};
    for j = 1:size(terminos, 1)
      cual = '';
      if ~isempty(inciso), cual = [inciso ') ']; end
      if size(terminos, 1) > 1, cual = sprintf('%stérmino %d: ', cual, j); end
      [r, p, e, k] = fracciones(terminos{j, 1}, terminos{j, 2});
      printf('%spolos = %s\n', cual, numeros(p));
      printf('%sresiduos = %s\n', cual, numeros(r));
      if max(e) > 1, printf('%spotencias de los términos r/(s − p)^k = %s\n', cual, numeros(e)); end
      if ~isempty(k), printf('%sparte entera = %s\n', cual, numeros(k)); end
    end
  end
  [r, p, e] = fracciones(num, den);
  printf('i(0) por la condición inicial = %s\n', numeros(i0));
  printf('i(0) por la inversa = %s\n', numeros(inversa(r, p, e, 0)));
  printf('i''(0) por la condición inicial = %s\n', numeros(di0));
  printf('i''(0) por la inversa = %s\n', numeros(derivada_inicial(r, p, e)));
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

function f = valor(terminos, t)
  % f(t): cada término racional, invertido por fracciones parciales, retardado y multiplicado por u(t - T).
  f = 0;
  for j = 1:size(terminos, 1)
    retardo = terminos{j, 3};
    if t >= retardo
      [r, p, e] = fracciones(terminos{j, 1}, terminos{j, 2});
      f = f + inversa(r, p, e, t - retardo);
    end
  end
end

function d = derivada_inicial(r, p, e)
  % Derivada en 0+ de la inversa: cada r t^(e-1)/(e-1)! e^(pt) aporta r p si e = 1, r si e = 2 y 0 si no.
  terminos = r .* (p .* (e == 1) + (e == 2));
  d = real(sum(terminos));
  if abs(d) < 1e-9 * sum(abs(terminos))   % residuo de redondeo de una suma que se anula: va a cero
    d = 0;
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
