function problema_17_72()
  % Problema 17.72 (Alexander y Sadiku, 3.ª ed., sección 17.8): pulsos de −10 y 10 con tres segundos en cero, T = 5 s.
  % Impar: bn = 20 (1 - cos(2 n pi/5))/(n pi).
  T = 5;   % período [s]
  a0 = 0;   % valor medio (cd)
  an = @(n) 0 * n;   % coeficientes de cos nω0t
  bn = @(n) 20 * (1 - cos(2 * n * pi / 5)) ./ (n * pi);   % coeficientes de sen nω0t
  printf('f(t) = %s\n', '$\dfrac{20}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{1 - \cos(2n\pi/5)}{n}\,\text{sen}\dfrac{2n\pi t}{5}$');
  printf('b1…b5 = %s\n', texto(limpio(bn(1:5))));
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
