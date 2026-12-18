function problema_17_3()
  % Problema 17.3 (Alexander y Sadiku, 3.ª ed., sección 17.2): escalera de 5 y 10, T = 4 s.
  % Tramos constantes: 5 en 0 < t < 1, 10 en 1 < t < 2, 0 en 2 < t < 4.
  T = 4;   % período [s]
  a0 = 3.75;   % valor medio (cd)
  an = @(n) -5 * sin(n * pi / 2) ./ (n * pi);   % coeficientes de cos nω0t
  bn = @(n) (5 + 5 * cos(n * pi / 2) - 10 * cos(n * pi)) ./ (n * pi);   % coeficientes de sen nω0t
  c0 = a0;
  cn = @(n) (an(n) - 1j * bn(n)) / 2;   % coeficientes complejos
  c = cn(1:6);
  amplitudes = limpio(2 * abs(c));
  fase = limpio(angle(c) * 180 / pi);
  fase(amplitudes == 0) = 0;   % sin amplitud, la fase no está definida
  printf('a0 = %s\n', texto(a0));
  printf('an = %s\n', '$-\dfrac{5}{n\pi}\,\text{sen}\dfrac{n\pi}{2}$');
  printf('bn = %s\n', '$\dfrac{5}{n\pi}\left(1 + \cos\dfrac{n\pi}{2} - 2\cos n\pi\right)$');
  printf('a1…a4 = %s\n', texto(limpio(an(1:4))));
  printf('b1…b4 = %s\n', texto(limpio(bn(1:4))));
  printf('An (n = 1…6) = %s\n', texto(amplitudes));
  printf('φn (n = 1…6) = %s °\n', texto(fase));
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
