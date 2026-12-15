function problema_17_27()
  % Problema 17.27 (Alexander y Sadiku, 3.ª ed., sección 17.3): rampa f = t en −1 < t < 1 y cero hasta t = 3, T = 4 s.
  % Impar: bn = -2 cos(n pi/2)/(n pi) + 4 sen(n pi/2)/(n pi)^2.
  T = 4;   % período [s]
  a0 = 0;   % valor medio (cd)
  an = @(n) 0 * n;   % coeficientes de cos nω0t
  bn = @(n) -2 * cos(n * pi / 2) ./ (n * pi) + 4 * sin(n * pi / 2) ./ (n * pi).^2;   % coeficientes de sen nω0t
  printf('a) simetría = %s\n', 'impar (sin media onda)');
  printf('b) a3 = %s\n', texto(0));
  printf('b) b3 = %s\n', texto(bn(3)));
  printf('bn = %s\n', '$-\dfrac{2}{n\pi}\cos\dfrac{n\pi}{2} + \dfrac{4}{n^2\pi^2}\,\text{sen}\dfrac{n\pi}{2}$');
  printf('c) Frms con n = 1…5 = %s\n', texto(sqrt(sum(bn(1:5).^2) / 2)));
  printf('c) Frms exacto = %s\n', texto(sqrt(1 / 6)));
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
