function problema_17_4()
  % Problema 17.4 (Alexander y Sadiku, 3.ª ed., sección 17.2): diente de sierra de 10 a 0, T = 2 s.
  % f = 10 - 5t en 0 < t < 2: a0 = 5, an = 0, bn = 10/(n pi).
  T = 2;   % período [s]
  a0 = 5;   % valor medio (cd)
  an = @(n) 0 * n;   % coeficientes de cos nω0t
  bn = @(n) 10 ./ (n * pi);   % coeficientes de sen nω0t
  c0 = a0;
  cn = @(n) (an(n) - 1j * bn(n)) / 2;   % coeficientes complejos
  c = cn(1:4);
  amplitudes = limpio(2 * abs(c));
  fase = limpio(angle(c) * 180 / pi);
  fase(amplitudes == 0) = 0;   % sin amplitud, la fase no está definida
  printf('f(t) = %s\n', '$5 + \dfrac{10}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{1}{n}\,\text{sen}\,n\pi t$');
  printf('An (n = 1…4) = %s\n', texto(amplitudes));
  printf('φn (n = 1…4) = %s °\n', texto(fase));
end

function x = limpio(x)
  % Pone en cero los restos de redondeo (menos de 1e-12 de la escala) y quita el signo de los ceros.
  escala = max([1, abs(x(:)).']);
  re = real(x);
  im = imag(x);
  re(abs(re) < 1e-12 * escala) = 0;
  im(abs(im) < 1e-12 * escala) = 0;
  if all(im == 0)
    x = re + 0;
  else
    x = complex(re + 0, im + 0);
  end
end

function s = texto(x)
  % Números con 6 cifras separados por comas; un complejo se escribe a+bj.
  partes = cell(1, numel(x));
  for k = 1:numel(x)
    if imag(x(k)) == 0
      partes{k} = sprintf('%.6g', real(x(k)));
    else
      partes{k} = sprintf('%.6g%+.6gj', real(x(k)), imag(x(k)));
    end
  end
  s = strjoin(partes, ', ');
end
