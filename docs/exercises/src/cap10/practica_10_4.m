function varargout = practica_10_4()
  % Problema de practica 10.4 (Alexander y Sadiku, 3.a ed., seccion 10.3): superlazo en ca (figura 10.11).
  % Planteo: Z I = V con el superlazo de los lazos 2 y 3 (I3 - I2 = 2). Io = I1.
  % Respuesta del libro: Io = 5.075 /5.943 grados A.
  Z = [15 - 4j,  4j,  -5;
       -5 + 4j,  4j,   5 - 6j;
       0,       -1,    1];
  V = [50; 0; 2];
  I = Z \ V;
  I1 = I(1); I2 = I(2); I3 = I(3);
  vT = 50 - 10*I1; vL = vT + 4j*(I1 - I2); vR = vT - 8j*I2;
  S = [10*abs(I1)^2, -4j*abs(I1 - I2)^2, 5*abs(I1 - I3)^2, 8j*abs(I2)^2, -6j*abs(I3)^2, ...
       50*conj(-I1), (vL - vR)*conj(2)] / 2;
  r = struct('Z', Z, 'V', V, 'I', I, 'Io', I1, 'S', S, 'sumaS', sum(S));
  if nargout > 0
    varargout{1} = r;
  else
    printf('Io = %.4f /%.3f grados A\n', abs(r.Io), angle(r.Io)*180/pi);
    printf('Suma de potencias complejas absorbidas: %.2e VA\n', abs(r.sumaS));
  end
end

%!test
%! r = practica_10_4();
%! assert(abs(r.Io), 5.075, 5e-4);
%! assert(angle(r.Io)*180/pi, 5.943, 0.01);
%! assert(abs(r.sumaS), 0, 1e-9);
