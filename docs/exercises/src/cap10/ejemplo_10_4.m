function varargout = ejemplo_10_4()
  % Ejemplo 10.4 (Alexander y Sadiku, 3.a ed., seccion 10.3): superlazo en ca (figuras 10.9 y 10.10).
  % Planteo: el sistema (10.4.7a) del libro, A I = B. Vo = -j2 (I1 - I2).
  % Respuesta del libro: Vo = 9.756 /222.32 grados V (MATLAB del libro: -7.2138 - 6.5655i).
  A = [8 - 2j,  2j,  -8,      0;
       0,       1,    0,      0;
       -8,     -5j,   8 - 4j, 6 + 5j;
       0,       0,   -1,      1];
  B = [10; -3; 0; 4];
  I = A \ B;
  I1 = I(1); I2 = I(2); I3 = I(3); I4 = I(4);
  Vo = -2j*(I1 - I2);
  vML = 10; vMR = Vo - 5j*(I2 - I4); vT = vML + 4j*I3;
  S = [-4j*abs(I3)^2, 8*abs(I1 - I3)^2, -2j*abs(I1 - I2)^2, 5j*abs(I2 - I4)^2, 6*abs(I4)^2, ...
       vML*conj(-I1), (Vo - vT)*conj(4), (0 - vMR)*conj(3)] / 2;
  r = struct('A', A, 'B', B, 'I', I, 'Vo', Vo, 'S', S, 'sumaS', sum(S));
  if nargout > 0
    varargout{1} = r;
  else
    printf('Vo = %.4f /%.2f grados V = %.4f %+.4fj V\n', abs(Vo), mod(angle(Vo)*180/pi, 360), real(Vo), imag(Vo));
    printf('Suma de potencias complejas absorbidas: %.2e VA\n', abs(r.sumaS));
  end
end

%!test
%! r = ejemplo_10_4();
%! assert(r.Vo, -7.2138 - 6.5655j, 1e-3);
%! assert(abs(r.Vo), 9.756, 5e-3);
%! assert(abs(r.sumaS), 0, 1e-9);
